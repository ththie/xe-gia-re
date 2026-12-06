import json
import re
import urllib.parse
import html as html_lib
from datetime import datetime, timezone
from pathlib import Path

BASE_URL = "https://xenow.vn"
DEFAULT_IMAGE = "https://i.ibb.co/Y4VSV1W9/ezgif-resized.jpg"
PHONE_DISPLAY = "0917 918 586"
PHONE_RAW = "0917918586"
MAX_SLUG_LEN = 75

STAR_FAVICON_SVG = (
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">'
    '<circle cx="32" cy="32" r="30" fill="#ff9800"/>'
    '<path fill="#ffffff" d="M32 6C32 21.5 42.5 32 58 32C42.5 32 32 42.5 32 58C32 42.5 21.5 32 6 32C21.5 32 32 21.5 32 6Z"/>'
    '</svg>'
)
STAR_FAVICON_URI = "data:image/svg+xml," + urllib.parse.quote(STAR_FAVICON_SVG)

NOISE_PHRASES = [
    "-nhap-km-hien-gia-tu-dong",
    "-hien-gia-tu-dong",
    "-nhap-km",
    "-giai-phap-tu-xenowvn",
    "-nhu-xe-nha-tai-xenowvn",
    "-sang-trong-tiet-kiem-30",
    "-dua-don-tan-noi",
]

FLOATING_STAR_CSS = """
.floating-container {
    position: fixed;
    bottom: 20px;
    right: 20px;
    z-index: 9999;
    display: flex;
    flex-direction: column;
    align-items: flex-end;
}
.main-trigger-btn {
    width: 50px;
    height: 50px;
    border-radius: 50%;
    background: linear-gradient(135deg, #ff9800, #f57c00);
    color: #fff;
    border: none;
    display: flex;
    align-items: center;
    justify-content: center;
    cursor: pointer;
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.3);
    outline: none;
    position: relative;
    z-index: 2;
    transition: transform 0.3s ease, background 0.3s ease;
}
.main-trigger-btn::after {
    content: '';
    position: absolute;
    width: 100%;
    height: 100%;
    border-radius: 50%;
    background: rgba(255, 152, 0, 0.5);
    z-index: -1;
    animation: postPulseWave 1.8s infinite cubic-bezier(0.215, 0.61, 0.355, 1);
}
@keyframes postPulseWave {
    0% { transform: scale(1); opacity: 0.9; }
    100% { transform: scale(1.7); opacity: 0; }
}
.sub-buttons-group {
    display: flex;
    flex-direction: column;
    gap: 8px;
    margin-bottom: 10px;
    opacity: 0;
    visibility: hidden;
    transform: translateY(15px) scale(0.8);
    transition: all 0.3s cubic-bezier(0.175, 0.885, 0.32, 1.275);
}
.floating-container.active .sub-buttons-group {
    opacity: 1;
    visibility: visible;
    transform: translateY(0) scale(1);
}
.floating-container.active .main-trigger-btn {
    background: linear-gradient(135deg, #e53935, #c62828);
    transform: rotate(45deg);
}
.floating-container.active .main-trigger-btn::after {
    display: none;
}
.float-btn {
    width: 44px;
    height: 44px;
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    color: #fff;
    text-decoration: none;
    font-size: 19px;
    box-shadow: 0 3px 8px rgba(0, 0, 0, 0.3);
    border: none;
    cursor: pointer;
}
.float-call { background-color: #e53935; }
.float-zalo { background-color: #0068ff; }
.float-intro { background-color: #007bff; font-size: 18px; }
.float-posts { background-color: #28a745; font-size: 17px; }
@keyframes postStarPulse {
    0% { transform: scale(1); filter: drop-shadow(0 0 2px rgba(255, 215, 0, 0.6)); }
    50% { transform: scale(1.15); filter: drop-shadow(0 0 10px rgba(255, 255, 255, 0.95)); }
    100% { transform: scale(1); filter: drop-shadow(0 0 2px rgba(255, 215, 0, 0.6)); }
}
.ai-star-icon {
    width: 26px;
    height: 26px;
    fill: #ffffff;
    animation: postStarPulse 2.2s infinite ease-in-out;
}
"""

STANDALONE_POST_CSS = """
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
    padding: 12px 12px 84px 12px;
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
.single-post-view {
    display: block !important;
}
.back-to-list-btn {
    display: none;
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
""" + FLOATING_STAR_CSS

FALLBACK_LAYOUT = """
<div id="singlePostView" class="single-post-view">
    <h2 id="detailTitle" style="color: #0066cc; font-size: 16px; margin-top: 5px; text-align: center;">__TITLE__</h2>
    <p id="detailDate" style="font-size: 11px; color: #888; font-style: italic; margin-bottom: 12px; text-align: center;">__DATE_TEXT__</p>
    <div id="detailContent" style="font-size: 14px; line-height: 1.7;">__CONTENT__</div>
    <div id="detailVideoContainer">__VIDEO_BLOCK__</div>
    <div class="article-brand-footer">
        <div class="abf-title">🚙 DỊCH VỤ DI CHUYỂN TIẾT KIỆM</div>
        <p>📍 Địa chỉ: 8/1A5 Đ Số 9, P. Hiệp Bình, TP. HCM</p>
        <p>✉️ Email: <a href="mailto:xenow.vn@gmail.com" style="color: #0066cc; text-decoration: none; font-weight: bold;">xenow.vn@gmail.com</a></p>
        <p>🌐 Website: <a href="https://xenow.vn" target="_blank" rel="noopener" style="color: #0066cc; text-decoration: none; font-weight: bold;">https://xenow.vn</a></p>
        <p>☎️ Hotline: <b>__PHONE_DISPLAY__</b></p>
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


def render_markdown_to_html(raw_body: str) -> str:
    if not raw_body:
        return ""
    if re.search(r"<[a-z][\s\S]*>", raw_body, re.IGNORECASE):
        return raw_body
    try:
        import markdown
        return markdown.markdown(raw_body, extensions=["extra", "nl2br"])
    except Exception:
        lines = []
        for block in re.split(r"\n\s*\n", raw_body.strip()):
            b = block.strip()
            if not b:
                continue
            b = re.sub(r"!\[([^\]]*)\]\(([^)]+)\)", r'<img src="\2" alt="\1">', b)
            b = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2" target="_blank" rel="noopener">\1</a>', b)
            b = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", b)
            if b.startswith("### "):
                lines.append(f"<h3>{b[4:]}</h3>")
            elif b.startswith("## "):
                lines.append(f"<h2>{b[3:]}</h2>")
            elif b.startswith("# "):
                lines.append(f"<h1>{b[2:]}</h1>")
            else:
                lines.append(f"<p>{b.replace(chr(10), '<br>')}</p>")
        return "\n".join(lines)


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
                        meta[k.strip()] = v.strip().strip('"').strip("\'")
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
                "content": render_markdown_to_html(body),
            })
    return items


def render_floating_star_menu() -> str:
    return f"""
<div id="floatingButtonsContainer" class="floating-container" onclick="event.stopPropagation()">
    <div class="sub-buttons-group">
        <a href="/?p=gioi-thieu" class="float-btn float-intro" onclick="autoCloseMenu()" title="Giới thiệu dịch vụ">📖</a>
        <a href="/?p=bai-viet" class="float-btn float-posts" onclick="autoCloseMenu()" title="Danh sách bài viết">📚</a>
        <a href="https://zalo.me/{PHONE_RAW}" id="floatingZaloLink" target="_blank" rel="noopener" class="float-btn float-zalo" onclick="autoCloseMenu()" title="Chat Zalo">💬</a>
        <a href="tel:{PHONE_RAW}" id="floatingCallLink" class="float-btn float-call" onclick="autoCloseMenu()" title="Gọi điện">📞</a>
    </div>
    <button type="button" class="main-trigger-btn ai-star-btn" onclick="toggleFloatingMenu(event)" title="Mở menu nhanh" aria-label="Mở menu nhanh">
        <svg class="ai-star-icon" viewBox="0 0 24 24"><path d="M12 2C12 7.5 16.5 12 22 12C16.5 12 12 16.5 12 22C12 16.5 7.5 12 2 12C7.5 12 12 7.5 12 2Z"/></svg>
    </button>
</div>
<script>
(function() {{
    var autoCloseTimer = null;
    window.toggleFloatingMenu = function(event) {{
        if (event) event.stopPropagation();
        var container = document.getElementById('floatingButtonsContainer');
        if (!container) return;
        container.classList.toggle('active');
        if (autoCloseTimer) clearTimeout(autoCloseTimer);
        if (container.classList.contains('active')) {{
            autoCloseTimer = setTimeout(function() {{
                container.classList.remove('active');
            }}, 5000);
        }}
    }};
    window.autoCloseMenu = function() {{
        if (autoCloseTimer) clearTimeout(autoCloseTimer);
        var container = document.getElementById('floatingButtonsContainer');
        if (container) container.classList.remove('active');
    }};
    document.addEventListener('click', function() {{
        window.autoCloseMenu();
    }});
}})();
</script>
"""


def render_post_page(post: dict, extracted_style: str, extracted_layout: str) -> str:
    slug = shorten_slug(post.get("slug") or post.get("title") or "")
    title = html_lib.escape(post.get("title") or "Bài viết - XENOW.VN")
    desc_raw = post.get("description") or f"{post.get('title', 'Bài viết')} - Dịch vụ di chuyển tiết kiệm XENOW.VN. Hotline: {PHONE_DISPLAY}."
    desc = html_lib.escape(desc_raw[:160])
    image = html_lib.escape(post.get("image") or DEFAULT_IMAGE)
    date_str = html_lib.escape(post.get("date") or "")
    canonical = f"{BASE_URL}/{slug}/"
    content_html = render_markdown_to_html(post.get("content") or post.get("body") or "")
    embed_url = get_youtube_embed(post.get("video") or "")
    video_block = (
        f'<div class="article-video-box"><iframe src="{html_lib.escape(embed_url)}" allowfullscreen loading="lazy"></iframe></div>'
        if embed_url else ""
    )
    date_text = f"📅 Ngày đăng: {date_str}" if date_str else ""
    combined_css = f"{extracted_style}\n{STANDALONE_POST_CSS}".strip()

    if "__TITLE__" in extracted_layout:
        inner_post_html = (
            extracted_layout
            .replace("__TITLE__", title)
            .replace("__DATE_TEXT__", date_text)
            .replace("__CONTENT__", content_html)
            .replace("__VIDEO_BLOCK__", video_block)
            .replace("__PHONE_DISPLAY__", PHONE_DISPLAY)
            .replace("__PHONE_RAW__", PHONE_RAW)
        )
    else:
        inner_post_html = extracted_layout
        inner_post_html = re.sub(
            r'(<h2\b[^>]*id="detailTitle"[^>]*>)[\s\S]*?(</h2>)',
            lambda m: m.group(1) + title + m.group(2),
            inner_post_html,
            count=1,
        )
        inner_post_html = re.sub(
            r'(<p\b[^>]*id="detailDate"[^>]*>)[\s\S]*?(</p>)',
            lambda m: m.group(1) + date_text + m.group(2),
            inner_post_html,
            count=1,
        )
        inner_post_html = re.sub(
            r'(<div\b[^>]*id="detailContent"[^>]*>)[\s\S]*?(</div>)',
            lambda m: m.group(1) + content_html + m.group(2),
            inner_post_html,
            count=1,
        )
        inner_post_html = re.sub(
            r'(<div\b[^>]*id="detailVideoContainer"[^>]*>)[\s\S]*?(</div>)',
            lambda m: m.group(1) + video_block + m.group(2),
            inner_post_html,
            count=1,
        )
        inner_post_html = inner_post_html.replace("0917 918 586", PHONE_DISPLAY)

    cta_html = f"""
            <div class="post-cta-btns">
                <a class="post-btn-zalo" href="https://zalo.me/{PHONE_RAW}" target="_blank" rel="noopener">💬 Chat Zalo ngay</a>
                <a class="post-btn-call" href="tel:{PHONE_RAW}">📞 Gọi {PHONE_DISPLAY}</a>
            </div>
    """

    body_html = f"""
<div class="post-page-shell">
    <div class="post-top-actions">
        <a class="btn-home-link" href="/">← Trang chủ XENOW.VN</a>
        <a class="btn-book-link" href="/#bookingForm">⚡ Đặt xe ngay</a>
    </div>
    {inner_post_html}
    {cta_html}
</div>
{render_floating_star_menu()}
"""

    return f"""<!DOCTYPE html>
<html lang="vi">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title} - XENOW.VN</title>
    <link rel="icon" type="image/svg+xml" href="{STAR_FAVICON_URI}">
    <link rel="apple-touch-icon" href="{STAR_FAVICON_URI}">
    <meta name="description" content="{desc}">
    <meta name="robots" content="index, follow">
    <link rel="canonical" href="{canonical}">
    <meta property="og:site_name" content="XENOW.VN">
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


def write_sitemap(clean_entries: list[tuple[str, str]]) -> None:
    today_iso = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    url_blocks = [
        f"  <url>\n    <loc>{BASE_URL}/</loc>\n    <lastmod>{today_iso}</lastmod>\n    <changefreq>daily</changefreq>\n    <priority>1.0</priority>\n  </url>"
    ]
    seen_locs = {f"{BASE_URL}/"}
    for slug, post_date in clean_entries:
        loc = f"{BASE_URL}/{slug}/"
        if loc in seen_locs:
            continue
        seen_locs.add(loc)
        lastmod = today_iso
        if post_date and re.match(r"^\d{4}-\d{2}-\d{2}", str(post_date).strip()):
            lastmod = str(post_date).strip()[:10]
        url_blocks.append(
            f"  <url>\n    <loc>{html_lib.escape(loc)}</loc>\n    <lastmod>{lastmod}</lastmod>\n    <changefreq>weekly</changefreq>\n    <priority>0.8</priority>\n  </url>"
        )
    xml = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "\n".join(url_blocks) + "\n</urlset>\n"
    Path("sitemap.xml").write_text(xml, encoding="utf-8")


def main():
    posts = load_posts()
    extracted_style, extracted_layout = load_index_template_parts()
    out_root = Path(".")
    out_root.mkdir(parents=True, exist_ok=True)

    generated = 0
    sitemap_entries = []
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
        legacy_dir = Path("bai-viet") / slug
        legacy_dir.mkdir(parents=True, exist_ok=True)
        (legacy_dir / "index.html").write_text(
            f'<!DOCTYPE html><html lang="vi"><head><meta charset="UTF-8">'
            f'<link rel="icon" type="image/svg+xml" href="{STAR_FAVICON_URI}">'
            f'<meta http-equiv="refresh" content="0; url=/{slug}/">'
            f'<link rel="canonical" href="{BASE_URL}/{slug}/">'
            f'<script>window.location.replace("/{slug}/");</script>'
            f'</head><body></body></html>',
            encoding="utf-8",
        )
        sitemap_entries.append((slug, p.get("date") or ""))
        generated += 1

    write_sitemap(sitemap_entries)
    print(f"Generated {generated} clean post pages under <slug>/index.html and updated sitemap.xml")


if __name__ == "__main__":
    main()
