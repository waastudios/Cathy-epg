"""官方节目表采集与检索命令行工具。"""

from __future__ import annotations

import argparse
from dataclasses import replace
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo
from pathlib import Path
import json
import sys

import requests

from .models import Programme, read_jsonl, write_jsonl
from .xmltv import write_xmltv
from .sources import (
    SourceUnavailable,
    collect_allente_no,
    collect_allente_v_sport,
    collect_astro,
    collect_canalplus_fr,
    collect_digi4k,
    collect_ee_uk_with_tvguide,
    collect_elta,
    collect_espn,
    collect_magenta_tv_sky_de,
    collect_now_hk,
    collect_peacock,
    collect_player_pl,
    collect_pluto_tv,
    collect_epgshare,
    collect_sling,
    collect_usa_west,
    collect_sbb_eurosport,
    collect_telus_tvplus,
    collect_virgin_uk_ultra,
    drain_notes,
)

DEFAULT_DATASET = Path("data/current_week.jsonl")
DEFAULT_STATUS = Path("data/status.json")
DEFAULT_XML = Path("data/epg.xml")
DEFAULT_XML_GZIP = Path("data/epg.xml.gz")


def _collect(args: argparse.Namespace) -> int:
    records = []
    collected_by_provider: dict[str, list[Programme]] = {}
    status: dict[str, dict[str, object]] = {}
    previous_records = []
    if args.output.exists():
        try:
            previous_records = read_jsonl(args.output)
        except (OSError, ValueError):
            # 损坏的旧快照不能阻塞本次完整刷新；没有可安全复用的数据时正常报错。
            previous_records = []
    previous_by_provider: dict[str, list[Programme]] = {}
    for previous in previous_records:
        provider = previous.get("provider")
        if not isinstance(provider, str):
            continue
        try:
            previous_programme = Programme(**previous)
        except TypeError:
            # 只复用符合当前模型的旧记录，避免历史格式污染本次输出。
            continue
        previous_by_provider.setdefault(provider, []).append(previous_programme)

    collectors = (
        ("astro", lambda: collect_astro(args.days)),
        ("now_hk", lambda: collect_now_hk(args.days)),
        # ELTA OTT（愛爾達）官方 CDN 每日节目单 JSON：体育 1–4 台与
        # 体育 MAX 1–10 台（宠物运动台不加），中文显示名与标题原样发布。
        ("elta", lambda: collect_elta(args.days)),
        ("allente_se", lambda: collect_allente_v_sport(args.days)),
        ("allente_no", lambda: collect_allente_no(args.days)),
        # EE TV 系列改走 tvguide.co.uk（40 频道，节目自带背景图）；tvguide 未收录的
        # 6 个 TNT Sports 溢出频道仍用 EE 官方接口补采。
        ("ee_uk", lambda: collect_ee_uk_with_tvguide(args.days)),
        # Telekom MagentaTV 的匿名官方生产节目表；XMLTV ID 使用用户指定 Sky Germany 频道号。
        ("sky_de", lambda: collect_magenta_tv_sky_de(args.days)),
        ("digi4k_ro", lambda: collect_digi4k(args.days)),
        # SBB Public EPG 一次认证后统一采集 Eurosport 1、2 和 4K。
        ("sbb_rs", lambda: collect_sbb_eurosport(args.days)),
        ("virgin_uk", lambda: collect_virgin_uk_ultra(args.days)),
        # Player.pl 匿名公开 EPG：Eurosport 1–4 与 Eleven Sports 1–4，波兰语标题译为英文。
        ("player_pl", lambda: collect_player_pl(args.days)),
        # 法国 Canal+ 官方 API：CANAL+ 主频道与 CANAL+ FOOT，法语标题译为英文。
        ("canalplus_fr", lambda: collect_canalplus_fr(args.days)),
        # Telus TV+（Optik TV）官方指南：Love Nature、Travelxp 4K 与 TSN 1–5，标题本身为英文。
        ("telus_tvplus", lambda: collect_telus_tvplus(args.days)),
        # Peacock 官方 BFF 指南：Tennis Channel 2（TC2.us，标题本身为英文）；
        # 接口单次窗口约 30 小时，靠四个错开起点拼接滚动覆盖。
        ("peacock", lambda: collect_peacock(args.days)),
        # Pluto TV（Paramount 自家平台）官方指南：Golazo Network（GolazoNet.us），
        # 标题本身为英文；按 24 小时分窗逐日拉取。
        ("pluto_tv", lambda: collect_pluto_tv(args.days)),
        # EPGSHARE 公开 XMLTV（用户指定来源）：US2 的四个 NBC Sports 地区
        # 频道（NBCSpBay/Bos/Philly/Cali.us，标题英文）、Tennis Channel
        # （TC.us，标题英文）与 Universo（Universo.us，西语标题译为英文），
        # 以及 US_LOCALS1 的
        # 迈阿密 Telemundo 51（WSCV.us，西语标题译为英文）、纽约 NBC 4
        # （WNBC-NY.us）、洛杉矶 NBC 4（WNBC-LA.us）与旧金山湾区 NBC
        # （KNTV.us），后三台标题均为英文；文件均约 4 天滚动。
        ("epgshare", lambda: collect_epgshare(args.days)),
        # Sling TV 官方 CMS：USA Network（usanetwork.us），标题本身为英文；
        # 按 24 小时分窗逐日拉取。
        ("sling", lambda: collect_sling(args.days)),
        # ESPN 官方 Watch Graph：ESPN、ESPN2、ESPNEWS、ESPNU 四台线性频道，
        # 标题本身为英文；按 UTC 日期逐日拉取。
        ("espn", lambda: collect_espn(args.days)),
        # USA Network 官网 Gracenote 节目单：USA Network 西部台
        #（usanetwork.west.us），标题本身为英文；按 UTC 日期逐日拉取。
        ("usanetwork", lambda: collect_usa_west(args.days)),
    )
    for provider, collector in collectors:
        try:
            result = collector()
            collected_by_provider[provider] = result
            entry: dict[str, object] = {"status": "ok", "records": len(result)}
            notes = drain_notes()
            if notes:
                entry["notes"] = notes
            status[provider] = entry
        except (SourceUnavailable, OSError, ValueError, requests.RequestException) as exc:
            fallback = previous_by_provider.get(provider, [])
            drain_notes()  # 失败来源的 notes 不带入下一个来源
            if fallback:
                collected_by_provider[provider] = fallback
                status[provider] = {
                    "status": "stale",
                    "records": len(fallback),
                    "message": str(exc),
                    "fallback": "previous_snapshot",
                }
            else:
                status[provider] = {"status": "error", "records": 0, "message": str(exc)}

    if args.incremental:
        # 每次只重新采集“今天”这一日；其余六日沿用上一份快照，形成连续 7 日滚动窗口。
        provider_zones = {
            "astro": ZoneInfo("Asia/Kuala_Lumpur"),
            "now_hk": ZoneInfo("Asia/Hong_Kong"),
            "elta": ZoneInfo("Asia/Taipei"),
            "allente_se": ZoneInfo("Europe/Stockholm"),
            "allente_no": ZoneInfo("Europe/Oslo"),
            "ee_uk": ZoneInfo("Europe/London"),
            "sky_de": ZoneInfo("Europe/Berlin"),
            "digi4k_ro": ZoneInfo("Europe/Bucharest"),
            "sbb_rs": ZoneInfo("Europe/Belgrade"),
            "virgin_uk": ZoneInfo("Europe/London"),
            "player_pl": ZoneInfo("Europe/Warsaw"),
            "canalplus_fr": ZoneInfo("Europe/Paris"),
            "telus_tvplus": ZoneInfo("UTC"),
            "peacock": ZoneInfo("UTC"),
            "pluto_tv": ZoneInfo("UTC"),
            "epgshare": ZoneInfo("UTC"),
            "sling": ZoneInfo("UTC"),
            "espn": ZoneInfo("UTC"),
            "usanetwork": ZoneInfo("UTC"),
        }

        def local_date(row: Programme, zone: ZoneInfo):
            try:
                return datetime.fromisoformat(row.start_at).astimezone(zone).date()
            except (TypeError, ValueError):
                return None

        merged: list[Programme] = []
        for provider, zone in provider_zones.items():
            today = datetime.now(zone).date()
            window_end = today + timedelta(days=7)
            previous = [
                row for row in previous_by_provider.get(provider, [])
                if (day := local_date(row, zone)) is not None and today <= day < window_end
            ]
            if status.get(provider, {}).get("status") == "ok":
                fresh = [
                    row for row in collected_by_provider.get(provider, [])
                    if (day := local_date(row, zone)) is not None and today <= day < window_end
                ]
                fresh_dates = {local_date(row, zone) for row in fresh}
                previous = [row for row in previous if local_date(row, zone) not in fresh_dates]
                merged.extend(previous)
                merged.extend(fresh)
            else:
                # 当天源站失败时，保留上一份 7 日快照，不因一次失败清空未来节目。
                merged.extend(previous)
        records = merged
    else:
        for provider in [item[0] for item in collectors]:
            records.extend(collected_by_provider.get(provider, []))

    # Do not call third-party guide interfaces during refresh. If a freshly
    # collected UK programme is unchanged, retain its existing direct image link.
    previous_images = {
        (row.provider, row.channel_id, row.start_at, row.title): (row.image_url, row.image_source_url)
        for row in previous_by_provider.get("ee_uk", []) + previous_by_provider.get("virgin_uk", []) + previous_by_provider.get("canalplus_fr", [])
        if row.image_url
    }
    if previous_images:
        records = [
            replace(
                row,
                image_url=previous_images[(row.provider, row.channel_id, row.start_at, row.title)][0],
                image_source_url=previous_images[(row.provider, row.channel_id, row.start_at, row.title)][1],
            )
            if not row.image_url and (row.provider, row.channel_id, row.start_at, row.title) in previous_images
            else row
            for row in records
        ]

    count = write_jsonl(records, args.output)
    channel_count, programme_count = write_xmltv(records, args.xml_output, args.xml_gzip_output)
    status["xmltv"] = {
        "status": "ok",
        "channels": channel_count,
        "programmes": programme_count,
        "xml_file": str(args.xml_output),
        "gzip_file": str(args.xml_gzip_output),
    }
    status["generated_at"] = datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")
    status["total_records"] = count
    args.status.parent.mkdir(parents=True, exist_ok=True)
    args.status.write_text(json.dumps(status, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(status, ensure_ascii=False, indent=2))
    return 0 if count else 2


def _search(args: argparse.Namespace) -> int:
    query = args.query.casefold()
    rows = read_jsonl(args.input)
    results = []
    for row in rows:
        if args.provider and row.get("provider") != args.provider:
            continue
        if args.channel and row.get("channel_number") != args.channel:
            continue
        if args.date and not row.get("start_at", "").startswith(args.date):
            continue
        searchable = f"{row.get('title', '')} {row.get('channel_name', '')}".casefold()
        if query in searchable:
            results.append(row)
    for row in results:
        print(
            "\t".join(
                [
                    row.get("start_at", ""),
                    row.get("end_at") or "",
                    row.get("provider", ""),
                    f"{row.get('channel_number', '')} {row.get('channel_name', '')}".strip(),
                    row.get("title", ""),
                ]
            )
        )
    print(f"{len(results)} result(s)", file=sys.stderr)
    return 0


def _preview(args: argparse.Namespace) -> int:
    """按北京时间输出今天、明天和后天的已发布节目预告。"""
    zone = ZoneInfo("Asia/Shanghai")
    today = datetime.now(zone).date()
    day_offsets = {
        "today": 0,
        "tomorrow": 1,
        "day-after-tomorrow": 2,
    }
    offsets = (day_offsets[args.day],) if args.day else (0, 1, 2)
    target_dates = {today + timedelta(days=offset) for offset in offsets}
    rows = read_jsonl(args.input)
    results: list[tuple[datetime, dict[str, str]]] = []
    for row in rows:
        if args.provider and row.get("provider") != args.provider:
            continue
        if args.channel and row.get("channel_number") != args.channel:
            continue
        try:
            start = datetime.fromisoformat(row["start_at"]).astimezone(zone)
            stop = datetime.fromisoformat(row["end_at"]).astimezone(zone) if row.get("end_at") else None
        except (KeyError, TypeError, ValueError):
            continue
        if start.date() not in target_dates:
            continue
        row["_preview_stop"] = stop.isoformat() if stop else ""
        results.append((start, row))
    for start, row in sorted(results, key=lambda item: (item[0], item[1].get("provider", ""), item[1].get("channel_number", ""))):
        stop = datetime.fromisoformat(row["_preview_stop"]).astimezone(zone) if row["_preview_stop"] else None
        print(
            "\t".join(
                [
                    start.strftime("%Y-%m-%d %H:%M"),
                    stop.strftime("%H:%M") if stop else "",
                    row.get("provider", ""),
                    f"{row.get('channel_number', '')} {row.get('channel_name', '')}".strip(),
                    row.get("title", ""),
                ]
            )
        )
    print(f"{len(results)} preview programme(s)", file=sys.stderr)
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Official-source-only weekly EPG collector and search tool")
    commands = parser.add_subparsers(dest="command", required=True)

    collect = commands.add_parser("collect", help="采集官方节目来源的一周节目表")
    collect.add_argument("--days", type=int, default=7, choices=range(1, 8), metavar="1..7")
    collect.add_argument("--incremental", action="store_true", help="只刷新今天，并与已有快照合并为连续 7 日窗口")
    collect.add_argument("--output", type=Path, default=DEFAULT_DATASET)
    collect.add_argument("--status", type=Path, default=DEFAULT_STATUS)
    collect.add_argument("--xml-output", type=Path, default=DEFAULT_XML)
    collect.add_argument("--xml-gzip-output", type=Path, default=DEFAULT_XML_GZIP)
    collect.set_defaults(func=_collect)

    search = commands.add_parser("search", help="检索已采集的节目表快照")
    search.add_argument("query", help="节目名或频道名关键词")
    search.add_argument("--input", type=Path, default=DEFAULT_DATASET)
    search.add_argument("--provider", choices=["astro", "now_hk", "allente_se", "allente_no", "ee_uk", "sky_de", "digi4k_ro", "sbb_rs", "virgin_uk"])
    search.add_argument("--channel")
    search.add_argument("--date", help="节目开始日期，格式 YYYY-MM-DD")
    search.set_defaults(func=_search)

    preview = commands.add_parser("preview", help="查看今天、明天、后天的节目预告（北京时间）")
    preview.add_argument("--input", type=Path, default=DEFAULT_DATASET)
    preview.add_argument("--day", choices=["today", "tomorrow", "day-after-tomorrow"], help="只查看其中一天；省略时输出三天")
    preview.add_argument("--provider", choices=["astro", "now_hk", "allente_se", "allente_no", "ee_uk", "sky_de", "digi4k_ro", "sbb_rs", "virgin_uk"])
    preview.add_argument("--channel")
    preview.set_defaults(func=_preview)
    return parser


def main() -> int:
    args = build_parser().parse_args()
    try:
        return args.func(args)
    except BrokenPipeError:
        # 允许 `epg search ... | head` 等常用管道写法正常结束。
        return 0


if __name__ == "__main__":
    raise SystemExit(main())
