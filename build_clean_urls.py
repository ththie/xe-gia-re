import json
import re
import html as html_lib
from pathlib import Path

BASE_URL = "https://xenow.vn"
DEFAULT_IMAGE = "https://i.ibb.co/Y4VSV1W9/ezgif-resized.jpg"
PHONE_DISPLAY = "0917 918 586"
PHONE_RAW = "0917918586"
MAX_SLUG_LEN = 75

# Các cụm nối dài thường gặp cần bỏ khi rút gọn slug
NOISE_PHRASES = [
    "-nhap-km-hien-gia-tu-dong",
    "-hien-gia-tu-dong",
    "-nhap-km",
    "-giai-phap-tu-xenowvn",
    "-nhu-xe-nha-tai-xenowvn",
    "-sang-trong-tiet-kiem-30",
    "-dua-don-tan-noi",
]

MOBILE_SAFE_CSS = """
html, body {
    overflow-x: hidden !important;
    max-width: 100% !important;
    box-sizing: border-box;
}
*, *::before, *::after {
    box-sizing: border-box;
}
body {
    font-family: Arial, sans-serif;
    margin: 0;
    padding: 12px;
    min-height: 100vh;
    background: linear-gradient(135deg, #0f4c81 0%, #1b262c 100%);
    color: #333;
}
.post-page-shell {
    width: 100%;
    max-width: 720px;
    margin: 10px auto 30px auto;
    background: #fff;
    border-radius: 12px;
    padding: 18px 16px 24px 16px;
    box-shadow: 0 10px 30px rgba(0,0,0,0.25);
    overflow-wrap: anywhere;
    word-break: break-word;
}
.post-top-actions {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 8px;
    flex-wrap: wrap;
    margin-bottom: 14px;
}
.btn-home-link {
    background: #e2e8f0;
    color: #0f172a;
    text-decoration: none;
    padding: 7px 12px;
    border-radius: 8px;
    font-weight: bold;
    font-size: 12.5px;
}
.btn-book-link {
    background: linear-gradient(135deg, #ff9800, #f57c00);
    color: #fff;
    text-decoration: none;
    padding: 7px 14px;
    border-radius: 16px;
    font-weight: bold;
    font-size: 12px;
}
#detailContent, #detailContent p, #detailContent div, #detailContent a {
    max-width: 100% !important;
    overflow-wrap: anywhere !important;
    word-break: break-word !important;
}
#detailContent img {
    width: 100% !important;
    max-width: 100% !important;
    height: auto !important;
    max-height: 420px;
    object-fit: cover;
    border-radius: 8px;
    margin: 14px 0 !important;
    display: block !important;
}
.article-video-box {
    margin: 18px 0;
    width: 100%;
    max-width: 100%;
    border-radius: 8px;
    overflow: hidden;
    background: #000;
}
.article-video-box iframe {
    width: 100% !important;
    max-width: 100% !important;
    height: 260px;
    border: 0;
    display: block;
}
@media (min-width: 500px) {
    .article-video-box iframe { height: 380px; }
}
.article-brand-footer {
    margin-top: 20px;
    padding: 14px;
    background: #f8f9fa;
    border: 1px solid #e0e0e0;
    border-left: 4px solid #0066cc;
    border-radius: 8px;
    font-size: 13px;
    line-height: 1.6;
    color: #333;
}
.article-brand-footer .abf-title {
    font-weight: bold;
    color: #0066cc;
    font-size: 14px;
    margin-bottom: 6px;
}
.post-cta-btns {
    display: flex;
    gap: 10px;
    flex-wrap: wrap;
    margin-top: 12px;
}
.post-btn-zalo {
    background: #0068ff;
    color: #fff;
    text-decoration: none;
    padding: 9px 14px;
    border-radius: 8px;
    font-weight: bold;
    font-size: 13px;
}
.post-btn-call {
    background: #e53935;
    color: #fff;
    text-decoration: none;
    padding: 9px 14px;
    border-radius: 8px;
    font-weight: bold;
    font-size: 13px;
}
"""

FALLBACK_LAYOUT = """
<div class="post-page-shell">
  <div class="post-top-actions">
    <a class="btn-home-link" href="/">← Trang chủ XENOW.VN</a>
    <a class="btn-book-link" href="/#bookingForm">⚡ Đặt xe ngay</a>
  </div>
  <div id="singlePostView" class="single-post-view" style="display:block;">
    <h2 id="detailTitle" style="color: #0066cc; font-size: 18px; margin-top: 5px; text-align: center;">__TITLE__</h2>
    <p id="detailDate" style="font-size: 12px; color: #888; font-style: italic; margin-bottom: 12px; text-align: center;">__DATE_TEXT__</p>
    <div id="detailContent" style="font-size: 14px; line-height: 1.7;">__CONTENT__</div>
    <div id="detailVideoContainer">__VIDEO_BLOCK__</div>
    <div class="article-brand-footer">
      <div class="abf-title">🚙 DỊCH VỤ DI CHUYỂN TIẾT KIỆM</div>
      <p>📍 Địa chỉ: 8/1A5 Đ Số 9, P. Hiệp Bình, TP. HCM</p>
      <p>✉️ Email: <a href="mailto:xenow.vn@gmail.com" style="color: #0066cc; text-decoration: none; font-weight: bold;">xenow.vn@gmail.com</a></p>
      <p>🌐 Website: <a href="https://xenow.vn" target="_blank" style="color: #0066cc; text-decoration: none; font-weight: bold;">https://xenow.vn</a></p>
      <p>☎️ Hotline: <b>__PHONE_DISPLAY__</b></p>
      <div class="post-cta-btns">
        <a class="post-btn-zalo" href="https://zalo.me/__PHONE_RAW__" target="_blank" rel="noopener">💬 Chat Zalo ngay</a>
        <a class="post-btn-call" href="tel:__PHONE_RAW__">📞 Gọi __PHONE_DISPLAY__</a>
      </div>
    </div>
  </div>
</div>
"""


def slugify(text: str) -> str:
    if not text:
        return ""
    s = str(text).lower().strip()
    s = re.sub(r"^[\d]{4}-[\d]{2}-[\d]{2}-", "", s)
    replacements = {
        "àáạảãâầấậẩẫăằắặẳẵ": "a",
        "èéẹẻẽêềếệểễ": "e",
        "ìíịỉĩ": "i",
        "òóọỏõôồốộổỗơờớợởỡ": "o",
        "ùúụủũưừứựửữ": "u",
        "ỳýỵỷỹ": "y",
        "đ": "d",
    }
    for chars, target in replacements.items():
        for ch in chars:
            s = s.replace(ch, target)
    s = re.sub(r"\s+", "-", s)
    s = re.sub(r"[^\w\-]+", "", s)
    s = re.sub(r"\-\-+", "-", s)
    return s.strip("-")


def shorten_slug(slug: str) -> str:
    s = slugify(slug)
    for phrase in NOISE_PHRASES:
        s = s.replace(phrase, "-")
    s = re.sub(r"\-\-+", "-", s).strip("-")

    if len(s) > MAX_SLUG_LEN:
        cut = s[:MAX_SLUG_LEN]
        if "-" in cut:
            cut = cut.rsplit("-", 1)[0]
        s = cut.strip("-") or s[:MAX_SLUG_LEN].strip("-")
    return s


def extract_between(text: str, start_marker: str, end_marker: str) -> str:
    pattern = re.escape(start_marker) + r"([\s\S]*?)" + re.escape(end_marker)
    m = re.search(pattern, text)
    return m.group(1).strip() if m else ""


def load_index_template_parts() -> tuple[str, str]:
    index_path = Path("index.html")
    if not index_path.exists():
        return "", FALLBACK_LAYOUT
    raw = index_path.read_text(encoding="utf-8")
    extracted_style = extract_between(raw, "<!-- CLEAN_POST_STYLE_START -->", "<!-- CLEAN_POST_STYLE_END -->")
    extracted_layout = extract_between(raw, "<!-- CLEAN_POST_LAYOUT_START -->", "<!-- CLEAN_POST_LAYOUT_END -->")
    return extracted_style, (extracted_layout or FALLBACK_LAYOUT)


def get_youtube_embed(url: str) -> str:
    if not url:
        return ""
    u = url.strip()
    m = re.search(r"(?:youtu\.be/|youtube\.com/(?:watch\?v=|shorts/|embed/))([a-zA-Z0-9_-]{11})", u)
    if m:
        return f"https://www.youtube.com/embed/{m.group(1)}"
    return ""


def load_posts() -> list:
    posts_path = Path("posts.json")
    if posts_path.exists():
        data = json.loads(posts_path.read_text(encoding="utf-8"))
        if isinstance(data, list) and len(data) > 0:
            return data

    content_dir = Path("content")
    items = []
    if content_dir.exists():
        for md_file in sorted(content_dir.glob("*.md")):
            raw_text = md_file.read_text(encoding="utf-8")
            meta = {}
            body = raw_text
            parts = raw_text.split("---")
            if len(parts) >= 3:
                for line in parts[1].splitlines():
                    if ":" in line:
                        k, v = line.split(":", 1)
                        meta[k.strip()] = v.strip().strip('"').strip("'")
                body = "---".join(parts[2:]).strip()
            slug = shorten_slug(meta.get("slug") or md_file.stem)
            items.append({
                "slug": slug,
                "title": meta.get("title") or slug,
                "date": meta.get("date") or "",
                "image": meta.get("image") or DEFAULT_IMAGE,
                "video": meta.get("video") or "",
                "description": meta.get("description") or "",
                "status": meta.get("status") or "published",
                "content": body,
            })
    return items


def render_post_page(post: dict, extracted_style: str, extracted_layout: str) -> str:
    slug = shorten_slug(post.get("slug") or post.get("title") or "")
    title = html_lib.escape(post.get("title") or "Bài viết - XENOW.VN")
    desc_raw = post.get("description") or f"{post.get('title', 'Bài viết')} - Dịch vụ di chuyển tiết kiệm XENOW.VN. Hotline: {PHONE_DISPLAY}."
    desc = html_lib.escape(desc_raw[:160])
    image = html_lib.escape(post.get("image") or DEFAULT_IMAGE)
    date_str = html_lib.escape(post.get("date") or "")
    canonical = f"{BASE_URL}/bai-viet/{slug}/"
    content_html = post.get("content") or post.get("body") or ""
    embed_url = get_youtube_embed(post.get("video") or "")
    video_block = (
        f'<div class="article-video-box"><iframe src="{html_lib.escape(embed_url)}" allowfullscreen loading="lazy"></iframe></div>'
        if embed_url else ""
    )
    date_text = f"📅 Ngày đăng: {date_str}" if date_str else ""
    combined_css = f"{extracted_style}\n{MOBILE_SAFE_CSS}".strip()

    body_html = (
        extracted_layout
        .replace("__TITLE__", title)
        .replace("__DATE_TEXT__", date_text)
        .replace("__CONTENT__", content_html)
        .replace("__VIDEO_BLOCK__", video_block)
        .replace("__PHONE_DISPLAY__", PHONE_DISPLAY)
        .replace("__PHONE_RAW__", PHONE_RAW)
    )

    return f"""<!DOCTYPE html>
<html lang="vi">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title} - XENOW.VN</title>
    <meta name="description" content="{desc}">
    <meta name="robots" content="index, follow">
    <link rel="canonical" href="{canonical}">
    <meta property="og:type" content="article">
    <meta property="og:url" content="{canonical}">
    <meta property="og:title" content="{title}">
    <meta property="og:description" content="{desc}">
    <meta property="og:image" content="{image}">
    <style>
{combined_css}
    </style>
</head>
<body>
{body_html}
</body>
</html>
"""


def main():
    posts = load_posts()
    extracted_style, extracted_layout = load_index_template_parts()
    out_root = Path("bai-viet")
    out_root.mkdir(parents=True, exist_ok=True)

    generated = 0
    for p in posts:
        if not isinstance(p, dict):
            continue
        if p.get("status") in ("hidden", "draft"):
            continue
        slug = shorten_slug(p.get("slug") or p.get("id") or p.get("title") or "")
        if not slug:
            continue
        post_dir = out_root / slug
        post_dir.mkdir(parents=True, exist_ok=True)
        (post_dir / "index.html").write_text(
            render_post_page(p, extracted_style, extracted_layout),
            encoding="utf-8",
        )
        generated += 1

    print(f"Generated {generated} clean post pages under bai-viet/<slug>/index.html")


if __name__ == "__main__":
    main()
