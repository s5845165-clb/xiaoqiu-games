#!/usr/bin/env python3
"""台灣房地產行銷文案產生器（繁體中文、合規用語）。"""

from __future__ import annotations

import argparse
import json
import re
from dataclasses import dataclass

SQFT_PER_PING = 35.5832
PROHIBITED_TERMS = [
    "保證增值",
    "穩賺不賠",
    "最後機會",
    "錯過不再",
    "立即下訂",
    "買到賺到",
]


@dataclass
class PropertyInput:
    property_size_ping: str
    layout: str
    location: str
    key_selling_points: list[str]


def sanitize_points(points: list[str]) -> list[str]:
    cleaned = [p.strip() for p in points if p and p.strip()]
    if not cleaned:
        raise ValueError("至少需要提供一個物件亮點。")
    for point in cleaned:
        for term in PROHIBITED_TERMS:
            if term in point:
                raise ValueError(f"亮點文字包含可能不合規用語：{term}")
    return cleaned


def normalize_size_to_ping(size_text: str) -> str:
    """將輸入坪數標準化為「xx坪」。支援 'xx 坪'、'xx ping'、'xx sq ft'。"""
    text = size_text.strip().lower()
    numeric_match = re.search(r"\d+(?:\.\d+)?", text)
    if not numeric_match:
        return size_text.strip()

    value = float(numeric_match.group())

    if "sq ft" in text or "square feet" in text or "ft" in text:
        ping_value = value / SQFT_PER_PING
        return f"{ping_value:.1f}坪"

    if "ping" in text or "坪" in text:
        return f"{value:g}坪"

    return f"{value:g}坪"


def compliant_cta() -> str:
    return "若想進一步了解格局與生活機能，歡迎私訊預約賞屋，實際感受空間尺度與採光。"


def compliance_note() -> str:
    return "本內容為物件行銷資訊，實際屋況與權狀資料以現場與正式文件為準。"


def build_location_hashtags(location: str) -> str:
    tokens = [token for token in re.split(r"[\s、，,/]+", location) if token]
    tags = [f"#{token}" for token in tokens[:2]]
    tags.extend(["#房市觀察", "#看屋筆記"])
    return " ".join(tags)


def build_video_script(data: PropertyInput) -> str:
    points = "、".join(data.key_selling_points[:3])
    lines = [
        f"先別滑走！{data.location}這間{data.property_size_ping}三房，第一眼就很有感。",
        f"格局是{data.layout}，動線俐落、空間分配剛剛好。",
        f"重點三個：{points}。",
        "節奏快、重點清楚，看完就能掌握這間房子的生活感。",
        compliant_cta(),
    ]
    return "\n".join(lines)


def build_opening_hook(data: PropertyInput) -> str:
    return (
        f"先別滑走！{data.location}這間{data.property_size_ping}、{data.layout}，"
        "3秒帶你抓到最關鍵的居住亮點。"
    )


def build_scene_suggestions(data: PropertyInput) -> str:
    scenes = [
        f"0-3秒｜超廣角外觀推進鏡頭：畫面帶出「{data.location}」與社區入口。",
        f"3-8秒｜玄關轉場到客廳：字幕疊加「{data.property_size_ping}／{data.layout}」。",
        "8-15秒｜客餐廳橫移鏡頭：強調採光、動線與空間連貫。",
        "15-22秒｜主臥＋衛浴快切：展示收納與日常使用機能。",
        "22-27秒｜廚房與陽台定鏡：補充通風與生活便利性。",
        "27-30秒｜回到客廳中景：收尾 CTA 與合規提醒字幕。",
    ]
    return "\n".join(f"- {scene}" for scene in scenes)


def build_subtitle_style(data: PropertyInput) -> str:
    lines = [
        f"{data.location} 精選三房",
        f"{data.property_size_ping}｜{data.layout}",
        "採光佳・動線順",
        "社區管理到位",
        "三房空間好規劃",
        "生活機能便利",
        "預約賞屋請私訊",
    ]
    return "\n".join(f"- {line}" for line in lines)


def build_threads_post(data: PropertyInput) -> str:
    points = "\n".join(f"・{p}" for p in data.key_selling_points[:4])
    lines = [
        f"{data.location}｜{data.property_size_ping}｜{data.layout}",
        "這間真的有記憶點，給你快速看重點：",
        points,
        "如果你在找兼顧通勤與生活機能的三房，這間可以先收藏。",
        compliant_cta(),
        compliance_note(),
        build_location_hashtags(data.location),
    ]
    return "\n".join(lines)


def build_facebook_post(data: PropertyInput) -> str:
    points = "、".join(data.key_selling_points)
    lines = [
        f"【{data.location} 住宅精選】",
        f"室內約{data.property_size_ping}，格局{data.layout}。",
        f"特色重點：{points}。",
        "整體節奏是「好整理、好居住、好運用」，特別適合重視日常機能的家庭。",
        compliant_cta(),
        compliance_note(),
    ]
    return "\n".join(lines)


def build_youtube_description(data: PropertyInput) -> str:
    bullets = "\n".join(f"- {p}" for p in data.key_selling_points)
    lines = [
        f"【3秒先看重點】{data.location}、{data.property_size_ping}、{data.layout}，這間主打實住與機能平衡。",
        "",
        "物件亮點：",
        bullets,
        "",
        "影片以快節奏帶看，聚焦空間配置、採光通風與周邊機能，幫你快速判斷是否符合需求。",
        compliant_cta(),
        compliance_note(),
        "",
        "提醒：本影片不提供價格施壓、誇大不實或違規保證性用語。",
    ]
    return "\n".join(lines)


def generate_marketing_assets(data: PropertyInput) -> dict[str, str]:
    return {
        "opening_hook_3s": build_opening_hook(data),
        "scene_suggestions_capcut": build_scene_suggestions(data),
        "subtitle_style_capcut": build_subtitle_style(data),
        "video_script_30s": build_video_script(data),
        "threads_post": build_threads_post(data),
        "facebook_post": build_facebook_post(data),
        "youtube_description": build_youtube_description(data),
    }


def render_human_readable_output(output: dict[str, str]) -> str:
    sections = [
        ("1. 開場Hook（前3秒）", output["opening_hook_3s"]),
        ("2. 分鏡建議（CapCut）", output["scene_suggestions_capcut"]),
        ("3. 字幕樣式（短句）", output["subtitle_style_capcut"]),
        ("4. 30秒影片口播", output["video_script_30s"]),
        ("5. Threads貼文", output["threads_post"]),
        ("6. Facebook貼文", output["facebook_post"]),
        ("7. YouTube說明", output["youtube_description"]),
    ]
    blocks = []
    for title, content in sections:
        blocks.append(f"{title}\n{'-' * len(title)}\n{content.strip()}")
    return "\n\n".join(blocks)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="產生台灣房地產行銷文案（繁體中文、合規）")
    parser.add_argument(
        "--property-size",
        required=True,
        help="坪數（例如 28 坪 或 995 sq ft；輸出將統一為坪）",
    )
    parser.add_argument("--layout", required=True, help="例如：3房2廳2衛")
    parser.add_argument("--location", required=True, help="例如：新北市汐止區")
    parser.add_argument(
        "--key-selling-points",
        required=True,
        nargs="+",
        help="物件亮點，範例：--key-selling-points '近台鐵汐科站' '前後陽台' '採光佳'",
    )
    parser.add_argument(
        "--format",
        choices=["json", "text"],
        default="text",
        help="輸出格式：text 或 json",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    data = PropertyInput(
        property_size_ping=normalize_size_to_ping(args.property_size),
        layout=args.layout.strip(),
        location=args.location.strip(),
        key_selling_points=sanitize_points(args.key_selling_points),
    )

    output = generate_marketing_assets(data)

    if args.format == "json":
        print(json.dumps(output, indent=2, ensure_ascii=False))
        return

    print(render_human_readable_output(output))


if __name__ == "__main__":
    main()
