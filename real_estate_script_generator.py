#!/usr/bin/env python3
"""台灣房地產行銷內容系統（繁體中文、合規、CapCut 友善）。"""

from __future__ import annotations

import argparse
import json
import re
from dataclasses import asdict, dataclass

SQFT_PER_PING = 35.5832

# 擴充合規黑名單：避免誇大、保證獲利、施壓成交等風險語句
PROHIBITED_TERMS = [
    "保證增值",
    "穩賺不賠",
    "保證獲利",
    "獲利翻倍",
    "零風險",
    "穩賺",
    "保證出租",
    "保證滿租",
    "最後機會",
    "錯過不再",
    "立即下訂",
    "今天不買就沒了",
    "買到賺到",
    "秒殺",
    "唯一釋出",
    "絕版",
]


@dataclass
class PropertyInput:
    property_size_ping: str
    layout: str
    location: str
    key_selling_points: list[str]


@dataclass
class StyleContent:
    hook: str
    video_script_30_45s: str
    threads_post: str
    facebook_post: str
    youtube_description: str


@dataclass
class ContentBundle:
    hook: dict[str, str]
    video_script_30_45s: dict[str, str]
    scene_suggestions_capcut: str
    subtitle_style_capcut: str
    threads_post: dict[str, str]
    facebook_post: dict[str, str]
    youtube_description: dict[str, str]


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
    text = size_text.strip().lower()
    numeric_match = re.search(r"\d+(?:\.\d+)?", text)
    if not numeric_match:
        return size_text.strip()

    value = float(numeric_match.group())
    if "sq ft" in text or "square feet" in text or "ft" in text:
        return f"{value / SQFT_PER_PING:.1f}坪"
    return f"{value:g}坪"


def compliant_cta() -> str:
    return "若想了解實際屋況與完整資料，歡迎私訊預約賞屋，現場感受最準。"


def compliance_note() -> str:
    return "本內容為行銷資訊，實際屋況、坪數與權利內容以現場及正式文件為準。"


def local_context(location: str) -> str:
    if "汐止" in location:
        return "通勤往南港、內湖的時間帶更好安排"
    if "內湖" in location:
        return "科技園區生活圈成熟，日常採買與通勤都方便"
    if "南港" in location:
        return "南港站與商辦生活圈完整，工作與生活銜接順"
    return "周邊生活機能與通勤條件具備彈性"


def build_location_hashtags(location: str) -> str:
    tokens = [t for t in re.split(r"[\s、，,/]+", location) if t]
    tags = [f"#{t}" for t in tokens[:2]]
    tags.extend(["#台灣房地產", "#看屋筆記"])
    return " ".join(tags)


def build_emotional_content(data: PropertyInput) -> StyleContent:
    p1, p2, p3 = (data.key_selling_points + ["生活機能", "空間規劃", "居住舒適"])[0:3]
    hook = f"先別滑走，{data.location}這間{data.property_size_ping}、{data.layout}，真的有『回家就想待著』的感覺。"
    video = "\n".join([
        hook,
        f"我自己帶看時很有感：格局{data.layout}，從客廳到房間動線很順，不會有壓迫感。",
        f"我最有感的三點是：{p1}、{p2}、{p3}。",
        f"再加上{local_context(data.location)}，整體是很耐住、很耐看的配置。",
        compliant_cta(),
    ])
    threads = "\n".join([
        f"{data.location}｜{data.property_size_ping}｜{data.layout}",
        "用在地房仲角度，這戶我會先放進口袋名單：",
        "\n".join(f"・{p}" for p in data.key_selling_points[:4]),
        "如果你想找的是住起來舒服、不是只看表面裝潢，這間值得先收藏。",
        compliant_cta(),
        compliance_note(),
        build_location_hashtags(data.location),
    ])
    facebook = "\n".join([
        f"【{data.location} 精選住宅】",
        f"室內約{data.property_size_ping}，格局{data.layout}。",
        f"亮點：{'、'.join(data.key_selling_points)}。",
        "整體空間感與生活動線協調，適合重視居住舒適度的家庭客。",
        compliant_cta(),
        compliance_note(),
    ])
    youtube = "\n".join([
        f"【情境帶看】{data.location}｜{data.property_size_ping}｜{data.layout}",
        "",
        "本集重點：",
        "\n".join(f"- {p}" for p in data.key_selling_points),
        "",
        "影片以 30–45 秒快節奏帶看，幫你先掌握居住感與實用機能。",
        compliant_cta(),
        compliance_note(),
    ])
    return StyleContent(hook, video, threads, facebook, youtube)


def build_rational_content(data: PropertyInput) -> StyleContent:
    p1, p2, p3 = (data.key_selling_points + ["管理條件", "空間效率", "交通條件"])[0:3]
    hook = f"3秒看重點：{data.location}、{data.property_size_ping}、{data.layout}，自住與長期持有邏輯都清楚。"
    video = "\n".join([
        hook,
        f"第一，格局{data.layout}，坪效與使用分區明確。",
        f"第二，核心亮點是{p1}、{p2}、{p3}。",
        f"第三，{local_context(data.location)}，日常與通勤成本可控。",
        "整體定位偏向穩健自住與中長期配置參考。",
        compliant_cta(),
    ])
    threads = "\n".join([
        f"{data.location}｜{data.property_size_ping}｜{data.layout}",
        "理性版快速重點（在地帶看觀點）：",
        "\n".join(f"・{p}" for p in data.key_selling_points[:4]),
        "看點在於格局效率、管理條件與生活圈成熟度。",
        compliant_cta(),
        compliance_note(),
        build_location_hashtags(data.location),
    ])
    facebook = "\n".join([
        f"【{data.location} 理性分析版】",
        f"產品條件：{data.property_size_ping}／{data.layout}。",
        f"重點項目：{'、'.join(data.key_selling_points)}。",
        "適合重視空間效率、管理品質與通勤可預期性的買方參考。",
        compliant_cta(),
        compliance_note(),
    ])
    youtube = "\n".join([
        f"【理性帶看】{data.location}｜{data.property_size_ping}｜{data.layout}",
        "",
        "內容結構：",
        "- 格局坪效與動線",
        "- 物件亮點與管理條件",
        "- 生活圈與通勤脈絡",
        "",
        "本影片不涉及任何保證性、誇大性或施壓成交語句，僅供看屋前資訊參考。",
        compliant_cta(),
        compliance_note(),
    ])
    return StyleContent(hook, video, threads, facebook, youtube)


def build_scene_suggestions(data: PropertyInput) -> str:
    scenes = [
        f"0-3秒｜外觀推進（廣角）→ 上字：{data.location}",
        f"3-8秒｜玄關進客廳（手持或穩定器）→ 上字：{data.property_size_ping} / {data.layout}",
        "8-15秒｜客餐廳橫移鏡頭 → 強調採光與空間深度",
        f"15-23秒｜房間空間快切 → 展示 {data.layout} 的實際使用感",
        "23-30秒｜廚房、衛浴、陽台細節鏡頭 → 補足機能說明",
        "30-38秒｜窗景或社區動線 → 補充生活圈與交通脈絡",
        "38-45秒｜回到客廳中景收尾 → CTA + 合規提醒",
    ]
    return "\n".join(f"- {s}" for s in scenes)


def build_subtitle_style(data: PropertyInput) -> str:
    lines = [
        f"{data.location} 精選 {data.layout}",
        f"{data.property_size_ping}｜{data.layout}",
        "採光佳・空間順",
        "社區管理有感",
        f"{data.layout} 規劃更彈性",
        "生活機能到位",
        "先收藏，再約看",
    ]
    return "\n".join(f"- {line}" for line in lines)


def generate_marketing_assets(data: PropertyInput) -> ContentBundle:
    emotional = build_emotional_content(data)
    rational = build_rational_content(data)
    return ContentBundle(
        hook={"emotional": emotional.hook, "rational": rational.hook},
        video_script_30_45s={"emotional": emotional.video_script_30_45s, "rational": rational.video_script_30_45s},
        scene_suggestions_capcut=build_scene_suggestions(data),
        subtitle_style_capcut=build_subtitle_style(data),
        threads_post={"emotional": emotional.threads_post, "rational": rational.threads_post},
        facebook_post={"emotional": emotional.facebook_post, "rational": rational.facebook_post},
        youtube_description={"emotional": emotional.youtube_description, "rational": rational.youtube_description},
    )


def validate_generated_content(bundle: ContentBundle, data: PropertyInput) -> None:
    all_text = "\n".join([
        *bundle.hook.values(),
        *bundle.video_script_30_45s.values(),
        bundle.scene_suggestions_capcut,
        bundle.subtitle_style_capcut,
        *bundle.threads_post.values(),
        *bundle.facebook_post.values(),
        *bundle.youtube_description.values(),
    ])

    # 基本一致性：核心欄位應在關鍵輸出中出現
    key_blocks = [
        bundle.hook["emotional"],
        bundle.hook["rational"],
        bundle.video_script_30_45s["emotional"],
        bundle.video_script_30_45s["rational"],
    ]
    for block in key_blocks:
        if data.layout not in block or data.property_size_ping not in block:
            raise ValueError("內容一致性檢查失敗：格局或坪數未正確帶入。")

    # 合規二次檢查：避免模板或拼接後出現禁用詞
    for term in PROHIBITED_TERMS:
        if term in all_text:
            raise ValueError(f"合規檢查失敗：輸出內容包含禁用詞「{term}」。")

    # 房型一致性：若 layout 有 n房，輸出不應出現不同房數
    expected_room = re.search(r"(\\d+)房", data.layout)
    if expected_room:
        expected = expected_room.group(1)
        for found in re.findall(r"(\\d+)房", all_text):
            if found != expected:
                raise ValueError("內容一致性檢查失敗：偵測到與輸入格局不一致的房數描述。")


def render_human_readable_output(bundle: ContentBundle) -> str:
    sections = [
        ("1. Hook", f"【情感版】\n{bundle.hook['emotional']}\n\n【理性版】\n{bundle.hook['rational']}"),
        ("2. 30秒影片口播", f"【情感版】\n{bundle.video_script_30_45s['emotional']}\n\n【理性版】\n{bundle.video_script_30_45s['rational']}"),
        ("3. Scene Suggestions", bundle.scene_suggestions_capcut),
        ("4. Subtitle Version", bundle.subtitle_style_capcut),
        ("5. Threads貼文", f"【情感版】\n{bundle.threads_post['emotional']}\n\n【理性版】\n{bundle.threads_post['rational']}"),
        ("6. Facebook貼文", f"【情感版】\n{bundle.facebook_post['emotional']}\n\n【理性版】\n{bundle.facebook_post['rational']}"),
        ("7. YouTube說明", f"【情感版】\n{bundle.youtube_description['emotional']}\n\n【理性版】\n{bundle.youtube_description['rational']}"),
    ]
    formatted = []
    for title, content in sections:
        formatted.append(f"{title}\n{'-' * len(title)}\n{content.strip()}")
    return "\n\n".join(formatted)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="台灣房地產內容系統（合規 + CapCut）")
    parser.add_argument("--property-size", help="例如：29坪 或 995 sq ft")
    parser.add_argument("--layout", help="例如：3房2廳2衛")
    parser.add_argument("--location", help="例如：汐止 福德一路")
    parser.add_argument("--key-selling-points", nargs="+", help="例如：採光佳 社區管理 三房空間 生活機能方便")
    parser.add_argument("--format", choices=["text", "json"], default="text")
    parser.add_argument("--interactive", action="store_true", help="啟用表單式輸入")
    return parser.parse_args()


def prompt_for_input() -> PropertyInput:
    print("請依序輸入物件資料（表單模式）")
    property_size = input("- 坪數（例如 29坪）: ").strip()
    layout = input("- 格局（例如 3房2廳2衛）: ").strip()
    location = input("- 地點（例如 汐止 福德一路）: ").strip()
    points = input("- 物件亮點（以空白分隔）: ").strip().split()
    return PropertyInput(
        property_size_ping=normalize_size_to_ping(property_size),
        layout=layout,
        location=location,
        key_selling_points=sanitize_points(points),
    )


def collect_input_from_args(args: argparse.Namespace) -> PropertyInput:
    missing = [
        field
        for field, value in [
            ("--property-size", args.property_size),
            ("--layout", args.layout),
            ("--location", args.location),
            ("--key-selling-points", args.key_selling_points),
        ]
        if not value
    ]
    if missing:
        raise ValueError(f"缺少必要參數：{', '.join(missing)}。或可改用 --interactive。")

    return PropertyInput(
        property_size_ping=normalize_size_to_ping(args.property_size),
        layout=args.layout.strip(),
        location=args.location.strip(),
        key_selling_points=sanitize_points(args.key_selling_points),
    )


def main() -> None:
    args = parse_args()
    data = prompt_for_input() if args.interactive else collect_input_from_args(args)
    bundle = generate_marketing_assets(data)
    validate_generated_content(bundle, data)

    if args.format == "json":
        print(json.dumps(asdict(bundle), indent=2, ensure_ascii=False))
        return

    print(render_human_readable_output(bundle))


if __name__ == "__main__":
    main()
