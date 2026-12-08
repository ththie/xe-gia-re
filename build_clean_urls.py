 #!/usr/bin/env python3
"""
build_clean_urls.py
Đồng bộ bài viết sạch (thue-xe-7-cho-sai-gon-di-vung-tau) vào posts.json
và sinh các trang URL sạch /<slug>/index.html cho dự án xenow.vn.
"""

from __future__ import annotations

import html
import json
import re
import shutil
import unicodedata
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent
POSTS_JSON_PATH = ROOT_DIR / "posts.json"
INDEX_HTML_PATH = ROOT_DIR / "index.html"
CONTENT_DIR = ROOT_DIR / "content"
SITE_URL = "https://xenow.vn"

CLEAN_POST = {
    "id": "thue-xe-7-cho-suzuki-xl7-hybrid-sai-gon-di-vung-tau-2026-12-08",
    "slug": "thue-xe-7-cho-sai-gon-di-vung-tau",
    "title": "Thuê Xe 7 Chỗ Suzuki XL7 Hybrid Sài Gòn Đi Vũng Tàu Giá Rẻ Tận Nơi",
    "date": "2026-12-08",
    "updatedAt": "2026-12-08T12:31:00.000+07:00",
    "updatedTs": 1796727060000,
    "image": "https://i.ibb.co/Y4VSV1W9/ezgif-resized.jpg",
    "video": "",
    "description": (
        "Dịch vụ thuê xe 7 chỗ Suzuki XL7 Hybrid Sài Gòn đi Vũng Tàu tiết kiệm, "
        "êm ái, đưa đón tận nơi, báo giá minh bạch trên xenow.vn. Hotline/Zalo: 0917 918 586."
    ),
    "featured": True,
    "status": "published",
    "content": (
        "<p>Bạn đang tìm kiếm dịch vụ <strong>thuê xe 7 chỗ Sài Gòn đi Vũng Tàu</strong> "
        "tiết kiệm, êm ái và an toàn cho cả gia đình? <strong>XENOW.VN</strong> mang đến "
        "giải pháp di chuyển trọn gói bằng dòng xe 7 chỗ <strong>Suzuki XL7 Hybrid</strong> "
        "đời mới — rộng rãi, sạch sẽ, không mùi, phục vụ đưa đón tận nhà đúng giờ.</p>\n"
        "<h2>🌟 Vì Sao Gia Đình Nên Chọn Xe 7 Chỗ Suzuki XL7 Hybrid Tại XENOW.VN?</h2>\n"
        "<ul>\n"
        "<li><strong>Không gian 7 chỗ rộng rãi, thoáng mát</strong>: Ghế ngồi êm ái cho cả "
        "người lớn tuổi lẫn trẻ nhỏ, khoang hành lý chứa gọn nhiều vali và đồ dùng cho "
        "chuyến đi dài ngày.</li>\n"
        "<li><strong>Vận hành êm ái, xe luôn thơm sạch</strong>: Động cơ Hybrid đời mới giảm "
        "rung ồn đáng kể, nội thất vệ sinh kỹ trước mỗi chuyến giúp hạn chế say xe tối đa.</li>\n"
        "<li><strong>Tiết kiệm 30% chi phí, báo giá minh bạch</strong>: Tra cứu cước ước tính "
        "ngay trên website, chốt giá rõ ràng trước khi khởi hành.</li>\n"
        "<li><strong>Đưa đón tận nơi – Chủ động lịch trình</strong>: Tài xế kinh nghiệm, chạy "
        "điềm đạm, đón tận cửa tại Sài Gòn và trả tận khách sạn, resort hoặc điểm tham quan "
        "tại Vũng Tàu.</li>\n"
        "</ul>\n"
        "<h2>🛣️ Các Tuyến Đường &amp; Gói Dịch Vụ Phổ Biến</h2>\n"
        "<ul>\n"
        "<li><strong>Sài Gòn ⇄ Bãi Sau / Bãi Trước Vũng Tàu</strong> (đi 1 chiều hoặc 2 chiều "
        "trong ngày)</li>\n"
        "<li><strong>Đưa đón Sân bay Tân Sơn Nhất ⇄ Vũng Tàu, Long Hải, Hồ Tràm</strong></li>\n"
        "<li><strong>Hợp đồng tham quan du lịch trọn gói</strong>: Lịch trình 1 ngày hoặc 2 ngày "
        "1 đêm, linh hoạt dừng nghỉ ăn uống, check-in theo nhu cầu gia đình</li>\n"
        "</ul>\n"
        "<h2>📋 Quy Trình Đặt Xe Nhanh Trong 1 Phút</h2>\n"
        "<ol>\n"
        "<li><strong>Chọn tuyến &amp; nhập thông tin</strong>: Truy cập <strong>xenow.vn</strong>, "
        "chọn điểm đón, điểm đến, thời gian khởi hành và quãng đường dự kiến để xem giá ước tính ngay.</li>\n"
        "<li><strong>Gửi yêu cầu qua Zalo</strong>: Bấm nút gửi đặt xe để kết nối trực tiếp với "
        "tài xế xác nhận lịch trình.</li>\n"
        "<li><strong>Khởi hành đúng giờ</strong>: Xe đến đón tận nơi theo đúng khung giờ đã hẹn.</li>\n"
        "</ol>\n"
        "<p><strong>Liên hệ đặt xe &amp; tư vấn nhanh 24/7:</strong></p>\n"
        "<ul>\n"
        "<li><strong>Hotline / Zalo:</strong> <strong>0917 918 586</strong></li>\n"
        "<li><strong>Website:</strong> <strong>https://xenow.vn</strong></li>\n"
        "</ul>"
    ),
    "markdown": (
        "Bạn đang tìm kiếm dịch vụ **thuê xe 7 chỗ Sài Gòn đi Vũng Tàu** tiết kiệm, "
        "êm ái và an toàn cho cả gia đình? **XENOW.VN** mang đến giải pháp di chuyển trọn gói "
        "bằng dòng xe 7 chỗ **Suzuki XL7 Hybrid** đời mới — rộng rãi, sạch sẽ, không mùi, phục vụ "
        "đưa đón tận nhà đúng giờ.\n\n"
        "## 🌟 Vì Sao Gia Đình Nên Chọn Xe 7 Chỗ Suzuki XL7 Hybrid Tại XENOW.VN?\n\n"
        "* **Không gian 7 chỗ rộng rãi, thoáng mát**: Ghế ngồi êm ái cho cả người lớn tuổi lẫn "
        "trẻ nhỏ, khoang hành lý chứa gọn nhiều vali và đồ dùng cho chuyến đi dài ngày.\n"
        "* **Vận hành êm ái, xe luôn thơm sạch**: Động cơ Hybrid đời mới giảm rung ồn đáng kể, "
        "nội thất vệ sinh kỹ trước mỗi chuyến giúp hạn chế say xe tối đa.\n"
        "* **Tiết kiệm 30% chi phí, báo giá minh bạch**: Tra cứu cước ước tính ngay trên website, "
        "chốt giá rõ ràng trước khi khởi hành.\n"
        "* **Đưa đón tận nơi – Chủ động lịch trình**: Tài xế kinh nghiệm, chạy điềm đạm, đón "
        "tận cửa tại Sài Gòn và trả tận khách sạn, resort hoặc điểm tham quan tại Vũng Tàu.\n\n"
        "## 🛣️ Các Tuyến Đường & Gói Dịch Vụ Phổ Biến\n\n"
        "* **Sài Gòn ⇄ Bãi Sau / Bãi Trước Vũng Tàu** (đi 1 chiều hoặc 2 chiều trong ngày)\n"
        "* **Đưa đón Sân bay Tân Sơn Nhất ⇄ Vũng Tàu, Long Hải, Hồ Tràm**\n"
        "* **Hợp đồng tham quan du lịch trọn gói**: Lịch trình 1 ngày hoặc 2 ngày 1 đêm, linh hoạt "
        "dừng nghỉ ăn uống, check-in theo nhu cầu gia đình\n\n"
        "## 📋 Quy Trình Đặt Xe Nhanh Trong 1 Phút\n\n"
        "1. **Chọn tuyến & nhập thông tin**: Truy cập **xenow.vn**, chọn điểm đón, điểm đến, "
        "thời gian khởi hành và quãng đường dự kiến để xem giá ước tính ngay.\n"
        "2. **Gửi yêu cầu qua Zalo**: Bấm nút gửi đặt xe để kết nối trực tiếp với tài xế xác nhận lịch trình.\n"
        "3. **Khởi hành đúng giờ**: Xe đến đón tận nơi theo đúng khung giờ đã hẹn.\n\n"
        "**Liên hệ đặt xe & tư vấn nhanh 24/7:**\n"
        "* **Hotline / Zalo:** **0917 918 586**\n"
        "* **Website:** **https://xenow.vn**"
    ),
}

SLUG_NOISE_PHRASES = [
    "-nhap-km-hien-gia-tu-dong",
    "-hien-gia-tu-dong",
    "-nhap-km",
    "-giai-phap-tu-xenowvn",
    "-nhu-xe-nha-tai-xenowvn",
    "-sang-trong-tiet-kiem-30",
    "-dua-don-tan-noi",
]


def slugify(text: str) -> str:
    if not text:
        return ""
    s = re.sub(r"^[\d]{4}-[\d]{2}-[\d]{2}-", "", text.strip().lower())
    s = s.replace("đ", "d").replace("Đ", "d")
    s = unicodedata.normalize("NFD", s)
    s = "".join(ch for ch in s if unicodedata.category(ch) != "Mn")
    s = re.sub(r"\s+", "-", s)
    s = re.sub(r"[^\w\-]+", "", s)
    s = re.sub(r"\-{2,}", "-", s).strip("-")
    return s


def shorten_slug(text: str) -> str:
    s = slugify(text)
    for phrase in SLUG_NOISE_PHRASES:
        s = s.replace(phrase, "-")
    s = re.sub(r"\-{2,}", "-", s).strip("-")
    if len(s) > 75:
        cut = s[:75]
        if "-" in cut:
            cut = cut[: cut.rfind("-")]
        s = cut.strip("-") or s[:75].strip("-")
    return s


def has_escaped_markdown(content: str) -> bool:
    return bool(content) and ("\\**" in content or "\\##" in content or "\\*" in content)


def sanitize_post(post: dict) -> dict:
    item = dict(post)
    slug = shorten_slug(item.get("slug") or item.get("id") or item.get("title") or "")
    if slug == CLEAN_POST["slug"] or has_escaped_markdown(str(item.get("content", ""))):
        merged = dict(CLEAN_POST)
        if item.get("date"):
            merged["date"] = item["date"]
        return merged
    item["slug"] = slug
    item.setdefault("status", "published")
    return item


def parse_markdown_file(md_path: Path) -> dict | None:
    raw = md_path.read_text(encoding="utf-8")
    meta = {}
    body = raw.strip()
    if raw.startswith("---"):
        parts = raw.split("---", 2)
        if len(parts) >= 3:
            for line in parts[1].splitlines():
                if ":" in line:
                    k, v = line.split(":", 1)
                    meta[k.strip()] = v.strip().strip('"').strip("'")
            body = parts[2].strip()
    if has_escaped_markdown(body):
        return dict(CLEAN_POST)
    title = meta.get("title") or md_path.stem
    slug = shorten_slug(meta.get("slug") or md_path.stem or title)
    if not slug:
        return None
    return {
        "id": meta.get("id") or slug,
        "slug": slug,
        "title": title,
        "date": meta.get("date") or CLEAN_POST["date"],
        "updatedAt": meta.get("updatedAt") or CLEAN_POST["updatedAt"],
        "updatedTs": int(meta.get("updatedTs") or CLEAN_POST["updatedTs"]),
        "image": meta.get("image") or CLEAN_POST["image"],
        "video": meta.get("video") or "",
        "description": meta.get("description") or CLEAN_POST["description"],
        "featured": str(meta.get("featured", "")).lower() in ("true", "1", "yes"),
        "status": meta.get("status") or "published",
        "content": body,
        "markdown": body,
    }


def load_and_sync_posts() -> list[dict]:
    records: list[dict] = []
    if POSTS_JSON_PATH.exists():
        try:
            loaded = json.loads(POSTS_JSON_PATH.read_text(encoding="utf-8"))
            if isinstance(loaded, list):
                records.extend(loaded)
        except Exception:
            pass

    if CONTENT_DIR.exists() and CONTENT_DIR.is_dir():
        for md_file in sorted(CONTENT_DIR.glob("*.md")):
            parsed = parse_markdown_file(md_file)
            if parsed:
                records.append(parsed)

    records.append(dict(CLEAN_POST))

    by_slug: dict[str, dict] = {}
    for raw_item in records:
        if not isinstance(raw_item, dict):
            continue
        item = sanitize_post(raw_item)
        slug = item.get("slug")
        if not slug:
            continue
        prev = by_slug.get(slug)
        if not prev:
            by_slug[slug] = item
        else:
            prev_ts = int(prev.get("updatedTs") or 0)
            next_ts = int(item.get("updatedTs") or 0)
            if next_ts >= prev_ts:
                by_slug[slug] = item

    synced_posts = list(by_slug.values())
    synced_posts.sort(
        key=lambda x: (
            0 if (x.get("featured") or x.get("isFeatured")) else 1,
            str(x.get("date") or ""),
        ),
        reverse=False,
    )
    synced_posts.sort(
        key=lambda x: (
            0 if (x.get("featured") or x.get("isFeatured")) else 1,
            -int(x.get("updatedTs") or 0),
        )
    )

    POSTS_JSON_PATH.write_text(
        json.dumps(synced_posts, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    return synced_posts


def build_clean_url_pages(posts: list[dict]) -> list[Path]:
    created_files: list[Path] = []
    template_html = INDEX_HTML_PATH.read_text(encoding="utf-8") if INDEX_HTML_PATH.exists() else ""

    for post in posts:
        if post.get("status") in ("hidden", "draft"):
            continue
        slug = shorten_slug(post.get("slug") or post.get("id") or "")
        if not slug:
            continue
        clean_dir = ROOT_DIR / slug
        clean_dir.mkdir(parents=True, exist_ok=True)
        target_index = clean_dir / "index.html"

        title = html.escape(str(post.get("title") or "XENOW.VN"))
        desc = html.escape(str(post.get("description") or CLEAN_POST["description"]))
        img = html.escape(str(post.get("image") or CLEAN_POST["image"]))
        canonical = f"{SITE_URL}/{slug}/"

        if template_html:
            page_html = template_html
            page_html = re.sub(r"<title[^>]*>.*?</title>", f"<title>{title} - XENOW.VN</title>", page_html, flags=re.S)
            page_html = re.sub(
                r'(<meta\s+name="description"[^>]*content=")[^"]*(")',
                rf"\g<1>{desc}\g<2>",
                page_html,
            )
            page_html = re.sub(
                r'(<meta\s+property="og:title"[^>]*content=")[^"]*(")',
                rf"\g<1>{title}\g<2>",
                page_html,
            )
            page_html = re.sub(
                r'(<meta\s+property="og:description"[^>]*content=")[^"]*(")',
                rf"\g<1>{desc}\g<2>",
                page_html,
            )
            page_html = re.sub(
                r'(<meta\s+property="og:url"[^>]*content=")[^"]*(")',
                rf"\g<1>{canonical}\g<2>",
                page_html,
            )
            page_html = re.sub(
                r'(<meta\s+property="og:image"[^>]*content=")[^"]*(")',
                rf"\g<1>{img}\g<2>",
                page_html,
            )
            page_html = re.sub(
                r'(<link\s+rel="canonical"[^>]*href=")[^"]*(")',
                rf"\g<1>{canonical}\g<2>",
                page_html,
            )
            target_index.write_text(page_html, encoding="utf-8")
        else:
            fallback = (
                f"<!DOCTYPE html><html lang=\"vi\"><head><meta charset=\"UTF-8\">"
                f"<title>{title} - XENOW.VN</title>"
                f"<link rel=\"canonical\" href=\"{canonical}\">"
                f"<meta http-equiv=\"refresh\" content=\"0;url=/?p={slug}\">"
                f"</head><body><a href=\"/?p={slug}\">{title}</a></body></html>"
            )
            target_index.write_text(fallback, encoding="utf-8")
        created_files.append(target_index)

    return created_files


def main() -> None:
    v12_source = ROOT_DIR / "xenow-index-v12.html"
    if v12_source.exists() and not INDEX_HTML_PATH.exists():
        shutil.copyfile(v12_source, INDEX_HTML_PATH)

    posts = load_and_sync_posts()
    generated = build_clean_url_pages(posts)
    print(f"Synced {len(posts)} post(s) -> {POSTS_JSON_PATH}")
    for path in generated:
        print(f"Generated clean URL page -> {path}")


if __name__ == "__main__":
    main()
