import json
import re
import html as html_lib
from pathlib import Path

BASE_URL = "https://xenow.vn"
DEFAULT_IMAGE = "https://i.ibb.co/Y4VSV1W9/ezgif-resized.jpg"
PHONE_DISPLAY = "0917 918 586"
PHONE_RAW = "0917918586"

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
            slug = slugify(meta.get("slug") or md_file.stem)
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

TEMPLATE = """<!DOCTYPE html>
<html lang="vi">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>__TITLE__ - XENOW.VN</title>
    <meta name="description" content="__DESC__">
    <meta name="robots" content="index, follow">
    <link rel="canonical" href="__CANONICAL__">
    <meta property="og:type" content="article">
    <meta property="og:url" content="__CANONICAL__">
    <meta property="og:title" content="__TITLE__">
    <meta property="og:description" content="__DESC__">
    <meta property="og:image" content="__IMAGE__">
    <style>
        body { font-family: Arial, sans-serif; margin: 0; padding: 14px; background: linear-gradient(135deg, #0f4c81 0%, #1b262c 100%); color: #222; }
        .wrap { max-width: 720px; margin: 0 auto; background: #fff; border-radius: 12px; padding: 20px; box-shadow: 0 8px 28px rgba(0,0,0,0.22); }
        .top-nav { display: flex; justify-content: space-between; align-items: center; gap: 10px; flex-wrap: wrap; margin-bottom: 16px; }
        .btn-home { background: #e2e8f0; color: #0f172a; text-decoration: none; padding: 8px 14px; border-radius: 8px; font-weight: bold; font-size: 13px; }
        .btn-book { background: #ff9800; color: #fff; text-decoration: none; padding: 8px 14px; border-radius: 8px; font-weight: bold; font-size: 13px; }
        h1 { color: #0066cc; font-size: 22px; line-height: 1.35; margin: 0 0 6px 0; }
        .meta-date { font-size: 12px; color: #64748b; font-style: italic; margin-bottom: 14px; }
        .cover-img { width: 100%; max-height: 400px; object-fit: cover; border-radius: 8px; margin-bottom: 16px; display: block; }
        .article-body { font-size: 15px; line-height: 1.7; color: #334155; }
        .article-body img { max-width: 100%; height: auto; border-radius: 8px; margin: 12px 0; }
        .video-box { margin: 18px 0; border-radius: 8px; overflow: hidden; background: #000; }
        .video-box iframe { width: 100%; height: 360px; border: 0; display: block; }
        .cta-box { margin-top: 22px; padding: 14px; background: #f8fafc; border-left: 4px solid #0066cc; border-radius: 8px; font-size: 13.5px; line-height: 1.6; }
        .cta-actions { display: flex; gap: 10px; flex-wrap: wrap; margin-top: 10px; }
        .btn-zalo { background: #0068ff; color: #fff; text-decoration: none; padding: 9px 14px; border-radius: 8px; font-weight: bold; font-size: 13px; }
        .btn-call { background: #e53935; color: #fff; text-decoration: none; padding: 9px 14px; border-radius: 8px; font-weight: bold; font-size: 13px; }
    </style>
</head>
<body>
    <div class="wrap">
        <div class="top-nav">
            <a class="btn-home" href="/">← Trang chủ XENOW.VN</a>
            <a class="btn-book" href="/">⚡ Đặt xe ngay</a>
        </div>
        <h1>__TITLE__</h1>
        __DATE_BLOCK__
        <img class="cover-img" src="__IMAGE__" alt="__TITLE__">
        <div class="article-body">__CONTENT__</div>
        __VIDEO_BLOCK__
        <div class="cta-box">
            <strong>DỊCH VỤ DI CHUYỂN TIẾT KIỆM – XENOW.VN</strong><br>
            Đặt xe 4–7 chỗ liên tỉnh, đưa đón sân bay, hợp đồng gia đình trọn gói.<br>
            Hotline / Zalo tư vấn nhanh: <strong>__PHONE_DISPLAY__</strong>
            <div class="cta-actions">
                <a class="btn-zalo" href="https://zalo.me/__PHONE_RAW__" target="_blank" rel="noopener">Chat Zalo ngay</a>
                <a class="btn-call" href="tel:__PHONE_RAW__">Gọi __PHONE_DISPLAY__</a>
            </div>
        </div>
    </div>
</body>
</html>
"""

def render_post_page(post: dict) -> str:
    slug = slugify(post.get("slug") or post.get("title") or "")
    title = html_lib.escape(post.get("title") or "Bài viết - XENOW.VN")
    desc_raw = post.get("description") or f"{post.get('title', 'Bài viết')} - Dịch vụ di chuyển tiết kiệm XENOW.VN. Hotline: {PHONE_DISPLAY}."
    desc = html_lib.escape(desc_raw[:160])
    image = html_lib.escape(post.get("image") or DEFAULT_IMAGE)
    date_str = html_lib.escape(post.get("date") or "")
    canonical = f"{BASE_URL}/bai-viet/{slug}/"
    content_html = post.get("content") or post.get("body") or ""
    embed_url = get_youtube_embed(post.get("video") or "")
    video_block = (
        f'<div class="video-box"><iframe src="{html_lib.escape(embed_url)}" allowfullscreen loading="lazy"></iframe></div>'
        if embed_url else ""
    )
    date_block = f'<div class="meta-date">Ngày đăng: {date_str}</div>' if date_str else ""

    return (
        TEMPLATE
        .replace("__TITLE__", title)
        .replace("__DESC__", desc)
        .replace("__CANONICAL__", canonical)
        .replace("__IMAGE__", image)
        .replace("__DATE_BLOCK__", date_block)
        .replace("__CONTENT__", content_html)
        .replace("__VIDEO_BLOCK__", video_block)
        .replace("__PHONE_DISPLAY__", PHONE_DISPLAY)
        .replace("__PHONE_RAW__", PHONE_RAW)
    )

def main():
    posts = load_posts()
    out_root = Path("bai-viet")
    out_root.mkdir(parents=True, exist_ok=True)
    generated = 0
    for p in posts:
        if not isinstance(p, dict):
            continue
        if p.get("status") in ("hidden", "draft"):
            continue
        slug = slugify(p.get("slug") or p.get("id") or p.get("title") or "")
        if not slug:
            continue
        post_dir = out_root / slug
        post_dir.mkdir(parents=True, exist_ok=True)
        (post_dir / "index.html").write_text(render_post_page(p), encoding="utf-8")
        generated += 1
    print(f"Generated {generated} clean post pages under bai-viet/<slug>/index.html")

if __name__ == "__main__":
    main()
