import html as html_lib
import json
import re
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

BASE_URL = "https://xenow.vn"
FIREBASE_POSTS_URL = "https://xenow-db-default-rtdb.firebaseio.com/xenow_posts.json"
DEFAULT_IMAGE = "https://i.ibb.co/Y4VSV1W9/ezgif-resized.jpg"
PHONE_DISPLAY = "0917 918 586"
PHONE_RAW = "0917918586"
MAX_SLUG_LEN = 75

THEME_COLOR = "#ced4da"
BG_GRADIENT = "linear-gradient(135deg, #e9ecef 0%, #ced4da 100%)"

NOISE_PHRASES = [
    "-nhap-km-hien-gia-tu-dong",
    "-hien-gia-tu-dong",
    "-nhap-km",
    "-giai-phap-tu-xenowvn",
    "-nhu-xe-nha-tai-xenowvn",
    "-sang-trong-tiet-kiem-30",
    "-dua-don-tan-noi",
]

STANDALONE_POST_CSS = f"""
html,
html.modern-gray,
body,
body.tech-blue,
body.eco-green,
body.modern-gray {{
    overflow-x: hidden !important;
    max-width: 100% !important;
    box-sizing: border-box;
    min-height: 100vh;
    background-color: {THEME_COLOR} !important;
    background-image: {BG_GRADIENT} !important;
    background-attachment: fixed !important;
    background-repeat: no-repeat !important;
    background-size: cover !important;
}}
*, *::before, *::after {{
    box-sizing: border-box;
}}
body,
body.tech-blue,
body.eco-green,
body.modern-gray {{
    font-family: Arial, sans-serif;
    margin: 0;
    padding: 12px;
    color: #333;
}}
.post-content a, .article-brand-footer a {{ color: #0d6efd; text-decoration: underline; }}
.post-page-shell {{
    width: 100%;
    max-width: 720px;
    margin: 10px auto 30px auto;
    background: #ffffff;
    border-radius: 12px;
    padding: 18px 16px 24px 34px;
    box-shadow: 0 5px 25px rgba(0, 0, 0, 0.14);
    border: 1px solid rgba(148, 163, 184, 0.35);
    overflow-wrap: anywhere;
    word-break: break-word;
}}
.post-top-actions {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 8px;
    flex-wrap: wrap;
    margin-bottom: 14px;
}}
.btn-home-link {{
    background: #475569;
    color: #fff;
    text-decoration: none;
    padding: 7px 12px;
    border-radius: 8px;
    font-weight: bold;
    font-size: 12.5px;
}}
.btn-book-link {{
    background: linear-gradient(135deg, #ff9800, #f57c00);
    color: #fff;
    text-decoration: none;
    padding: 7px 14px;
    border-radius: 16px;
    font-weight: bold;
    font-size: 12px;
}}
h1#detailTitle {{
    color: #0066cc;
    font-size: 18px;
    line-height: 1.35;
    margin: 6px 0 4px 0;
    text-align: center;
}}
.single-post-view {{
    display: block !important;
}}
.back-to-list-btn {{
    display: none;
}}
#detailContent, #detailContent p, #detailContent div, #detailContent a {{
    max-width: 100% !important;
    overflow-wrap: anywhere !important;
    word-break: break-word !important;
    line-height: 1.38;
}}
#detailContent .ql-align-center,
#detailContent p.ql-align-center,
#detailContent h1.ql-align-center,
#detailContent h2.ql-align-center,
#detailContent h3.ql-align-center,
#detailContent div.ql-align-center {{
    text-align: center !important;
}}
#detailContent .ql-align-right,
#detailContent p.ql-align-right,
#detailContent div.ql-align-right {{
    text-align: right !important;
}}
#detailContent .ql-align-justify,
#detailContent p.ql-align-justify,
#detailContent div.ql-align-justify {{
    text-align: justify !important;
}}
#detailContent p {{
    margin: 0 0 4px 0;
}}
#detailContent p.img-caption,
#detailContent p.ql-img-caption,
#detailContent figcaption,
#detailContent .caption-xs,
#detailContent .caption-sm,
#detailContent .caption-md {{
    font-style: italic;
    color: #64748b;
    text-align: center !important;
    line-height: 1.4;
    margin: -4px 0 8px 0 !important;
}}
#detailContent p.img-caption,
#detailContent p.ql-img-caption,
#detailContent figcaption,
#detailContent .caption-sm {{
    font-size: 13px !important;
}}
#detailContent .caption-xs {{
    font-size: 12px !important;
}}
#detailContent .caption-md {{
    font-size: 14.5px !important;
}}
#detailContent img {{
    width: 100% !important;
    max-width: 100% !important;
    height: auto !important;
    max-height: 420px;
    object-fit: cover;
    border-radius: 8px;
    margin: 12px 0 !important;
    display: block !important;
}}
.article-video-box {{
    margin: 16px 0;
    width: 100%;
    max-width: 100%;
    border-radius: 8px;
    overflow: hidden;
    background: #000;
}}
.article-video-box iframe {{
    width: 100% !important;
    max-width: 100% !important;
    height: 260px;
    border: 0;
    display: block;
}}
@media (min-width: 500px) {{
    .article-video-box iframe {{ height: 380px; }}
}}
.article-brand-footer {{
    margin-top: 18px;
    padding: 14px;
    background: #f8f9fa;
    border: 1px solid #e0e0e0;
    border-left: 4px solid #0066cc;
    border-radius: 8px;
    font-size: 13px;
    line-height: 1.55;
    color: #333;
}}
.article-brand-footer .abf-title {{
    font-weight: bold;
    color: #0066cc;
    font-size: 14px;
    margin-bottom: 6px;
}}
.post-cta-btns {{
    display: flex;
    gap: 10px;
    flex-wrap: wrap;
    margin-top: 12px;
}}
.post-btn-zalo {{
    background: #0068ff;
    color: #fff;
    text-decoration: none;
    padding: 9px 14px;
    border-radius: 8px;
    font-weight: bold;
    font-size: 13px;
}}
.post-btn-call {{
    background: #e53935;
    color: #fff;
    text-decoration: none;
    padding: 9px 14px;
    border-radius: 8px;
    font-weight: bold;
    font-size: 13px;
}}
"""

FALLBACK_LAYOUT = """
<div id="singlePostView" class="single-post-view">
    <h1 id="detailTitle">__TITLE__</h1>
    <p id="detailDate" style="font-size: 11px; color: #888; font-style: italic; margin-bottom: 12px; text-align: center;">__DATE_TEXT__</p>
    <div id="detailContent" style="font-size: 14px; line-height: 1.38;">__CONTENT__</div>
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


def clean_raw_escapes(text: str) -> str:
    if not text:
        return ""
    s = str(text)
    s = re.sub(r"\\+\*", "*", s)
    s = re.sub(r"\\+#", "#", s)
    s = re.sub(r"\\+`", "`", s)
    return s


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
    if m:
        return m.group(1).strip()
    alt_start = start_marker.replace("<!--", "/*").replace("-->", "*/")
    alt_end = end_marker.replace("<!--", "/*").replace("-->", "*/")
    alt_pattern = re.escape(alt_start) + r"([\s\S]*?)" + re.escape(alt_end)
    m2 = re.search(alt_pattern, text)
    return m2.group(1).strip() if m2 else ""


def load_index_template_parts() -> tuple[str, str]:
    index_path = Path("index.html")
    if not index_path.exists():
        for cand in ("index_synced-v19-scrollnav.html", "index_synced-v19.html"):
            if Path(cand).exists():
                index_path = Path(cand)
                break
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


def build_video_box_html(embed_url: str) -> str:
    if not embed_url:
        return ""
    return f'<div class="article-video-box"><iframe src="{html_lib.escape(embed_url)}" allowfullscreen loading="lazy"></iframe></div>'


def inject_video_placeholders(content_html: str, default_video_url: str) -> tuple[str, str]:
    used_inline = False

    def _replace_tag(match: re.Match) -> str:
        nonlocal used_inline
        custom_url = (match.group(1) or "").strip()
        embed_url = get_youtube_embed(custom_url or default_video_url)
        if not embed_url:
            return ""
        used_inline = True
        return build_video_box_html(embed_url)

    updated_html = re.sub(r"\[VIDEO(?::([^\]]+))?\]", _replace_tag, content_html or "", flags=re.IGNORECASE)

    def _replace_url_paragraph(match: re.Match) -> str:
        nonlocal used_inline
        embed_url = get_youtube_embed(match.group(1))
        if not embed_url:
            return match.group(0)
        used_inline = True
        return build_video_box_html(embed_url)

    updated_html = re.sub(
        r"<p>\s*(https?://(?:www\.)?(?:youtube\.com/(?:watch\?v=|shorts/|embed/)|youtu\.be/)[^\s<]+)\s*</p>",
        _replace_url_paragraph,
        updated_html,
        flags=re.IGNORECASE,
    )

    if used_inline:
        return updated_html, ""
    fallback_embed = get_youtube_embed(default_video_url)
    return updated_html, build_video_box_html(fallback_embed)


def _convert_inline_markdown_outside_tags(html_text: str) -> str:
    parts = re.split(r"(<[^>]+>)", html_text)
    out = []
    for part in parts:
        if part.startswith("<") and part.endswith(">"):
            out.append(part)
            continue
        p = part
        p = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", p)
        p = re.sub(r"__(.+?)__", r"<strong>\1</strong>", p)
        p = re.sub(r"(?<!\*)\*(?!\*)([^*\n]+?)(?<!\*)\*(?!\*)", r"<em>\1</em>", p)
        out.append(p)
    return "".join(out)


def render_markdown_to_html(raw_body: str) -> str:
    if not raw_body:
        return ""
    cleaned = clean_raw_escapes(raw_body).strip()
    has_html = bool(re.search(r"<[a-z][\s\S]*>", cleaned, re.IGNORECASE))

    if has_html:
        cleaned = re.sub(
            r"<p[^>]*>\s*#{1,6}\s*([^<]+?)\s*</p>",
            r"<h2>\1</h2>",
            cleaned,
            flags=re.IGNORECASE,
        )
        cleaned = re.sub(
            r"(^|\n)\s*#{1,6}\s+([^\n<]+)",
            r"\1<h2>\2</h2>",
            cleaned,
        )
        return _convert_inline_markdown_outside_tags(cleaned)

    try:
        import markdown
        rendered = markdown.markdown(cleaned, extensions=["extra", "nl2br"])
        return _convert_inline_markdown_outside_tags(rendered)
    except Exception:
        lines = []
        for block in re.split(r"\n\s*\n", cleaned):
            b = block.strip()
            if not b:
                continue
            b = re.sub(r"!\[([^\]]*)\]\(([^)]+)\)", r'<img src="\2" alt="\1">', b)
            b = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2" target="_blank" rel="noopener">\1</a>', b)
            if b.startswith("### "):
                lines.append(f"<h3>{_convert_inline_markdown_outside_tags(b[4:])}</h3>")
            elif b.startswith("## "):
                lines.append(f"<h2>{_convert_inline_markdown_outside_tags(b[3:])}</h2>")
            elif b.startswith("# "):
                lines.append(f"<h2>{_convert_inline_markdown_outside_tags(b[2:])}</h2>")
            else:
                lines.append(f"<p>{_convert_inline_markdown_outside_tags(b.replace(chr(10), '<br>'))}</p>")
        return "\n".join(lines)


def _normalize_compare_text(text: str) -> str:
    t = re.sub(r"<[^>]+>", " ", text or "")
    t = html_lib.unescape(t).lower()
    return re.sub(r"[^\w\s]", "", re.sub(r"\s+", " ", t)).strip()


def polish_article_seo_html(content_html: str, title_text: str) -> str:
    cleaned = re.sub(r"[\u200b\u200c\u200d\ufeff]", "", content_html or "")
    cleaned = re.sub(r"<p>(?:\s|&nbsp;|<br\s*/?>)*</p>", "", cleaned, flags=re.IGNORECASE)

    title_norm = _normalize_compare_text(title_text)
    head_match = re.match(r"^\s*<(h[12])\b[^>]*>([\s\S]*?)</\1>\s*", cleaned, flags=re.IGNORECASE)
    if head_match and title_norm:
        head_norm = _normalize_compare_text(head_match.group(2))
        if head_norm == title_norm or (len(head_norm) > 15 and head_norm in title_norm):
            cleaned = cleaned[head_match.end():]

    def _fix_img_alt(match: re.Match) -> str:
        tag = match.group(0)
        alt_match = re.search(r'\balt\s*=\s*(["\'])(.*?)\1', tag, flags=re.IGNORECASE)
        if alt_match and alt_match.group(2).strip():
            return tag
        safe_alt = html_lib.escape(f"{title_text} - XENOW.VN")
        if alt_match:
            return re.sub(r'\balt\s*=\s*(["\']).*?\1', f'alt="{safe_alt}"', tag, count=1, flags=re.IGNORECASE)
        return tag[:-1] + f' alt="{safe_alt}">'

    cleaned = re.sub(r"<strong>\s*</strong>", "", cleaned, flags=re.IGNORECASE)
    cleaned = re.sub(
        r"<p><strong>([^<]{8,90})</strong></p>",
        lambda m: m.group(0) if re.search(r"[.!?]$", m.group(1).strip()) else f"<h2>{m.group(1).strip()}</h2>",
        cleaned,
        flags=re.IGNORECASE,
    )

    def _upgrade_caption(match: re.Match) -> str:
        img_block, p_attrs, inner = match.group(1), match.group(2), match.group(3)
        plain = re.sub(r"<[^>]+>", "", inner).strip()
        if plain and len(plain) <= 105 and not re.search(r"[.!?]$", plain):
            if "img-caption" not in p_attrs:
                p_attrs = re.sub(r'class="', 'class="img-caption ', p_attrs, count=1)
        return f"{img_block}<p{p_attrs}>{inner}</p>"

    cleaned = re.sub(
        r'(<p[^>]*>\s*<img\b[^>]*>\s*</p>)\s*<p([^>]*class="[^"]*ql-align-center[^"]*"[^>]*)>([\s\S]*?)</p>',
        _upgrade_caption,
        cleaned,
        flags=re.IGNORECASE,
    )
    return re.sub(r"<img\b[^>]*>", _fix_img_alt, cleaned, flags=re.IGNORECASE)


def build_post_schema_script(post: dict, raw_title: str, desc_raw: str, canonical: str) -> str:
    published = post.get("date") or datetime.now(timezone.utc).strftime("%Y-%m-%d")
    modified = post.get("updatedAt") or post.get("dateModified") or published
    graph = [
        {
            "@type": "Article",
            "headline": raw_title,
            "description": desc_raw[:160],
            "image": [post.get("image") or DEFAULT_IMAGE],
            "datePublished": published,
            "dateModified": modified,
            "author": {"@type": "Person", "name": "Trần Hưng Thiên"},
            "publisher": {
                "@type": "Organization",
                "name": "XENOW.VN - Dịch Vụ Di Chuyển Tiết Kiệm",
                "url": BASE_URL,
            },
            "mainEntityOfPage": canonical,
        },
        {
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Trang chủ", "item": f"{BASE_URL}/"},
                {"@type": "ListItem", "position": 2, "name": raw_title, "item": canonical},
            ],
        },
    ]
    video_url = (post.get("video") or "").strip()
    content_blob = str(post.get("content") or post.get("body") or "")
    yt_match = re.search(r"(?:youtu\.be/|youtube\.com/(?:watch\?v=|shorts/|embed/))([a-zA-Z0-9_-]{11})", video_url or content_blob)
    if yt_match:
        vid = yt_match.group(1)
        graph.append({
            "@type": "VideoObject",
            "name": raw_title,
            "description": desc_raw[:160],
            "thumbnailUrl": [post.get("image") or f"https://i.ytimg.com/vi/{vid}/hqdefault.jpg"],
            "uploadDate": published,
            "embedUrl": f"https://www.youtube.com/embed/{vid}",
        })
    schema_obj = {
        "@context": "https://schema.org",
        "@graph": graph,
    }
    schema_json = json.dumps(schema_obj, ensure_ascii=False).replace("</", "<\\/")
    return f'<script type="application/ld+json">{schema_json}</script>'


def fetch_firebase_posts() -> list:
    try:
        req = urllib.request.Request(
            FIREBASE_POSTS_URL,
            headers={"User-Agent": "Mozilla/5.0 (compatible; XENOW-Builder/1.0)"},
        )
        with urllib.request.urlopen(req, timeout=15) as resp:
            raw = resp.read().decode("utf-8")
            data = json.loads(raw)
            if isinstance(data, list):
                return [item for item in data if isinstance(item, dict)]
            if isinstance(data, dict):
                return [item for item in data.values() if isinstance(item, dict)]
    except Exception as exc:
        print(f"Warning: Could not fetch Firebase posts ({exc}); falling back to local files.")
    return []


def load_posts() -> list:
    merged_by_slug = {}

    posts_path = Path("posts.json")
    if posts_path.exists():
        try:
            data = json.loads(posts_path.read_text(encoding="utf-8"))
            if isinstance(data, list):
                for item in data:
                    if not isinstance(item, dict):
                        continue
                    s = shorten_slug(item.get("slug") or item.get("id") or item.get("title") or "")
                    if s:
                        item["slug"] = s
                        merged_by_slug[s] = item
        except Exception:
            pass

    content_dir = Path("content")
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
            if slug and slug not in merged_by_slug:
                merged_by_slug[slug] = {
                    "slug": slug,
                    "title": meta.get("title") or slug,
                    "date": meta.get("date") or "",
                    "image": meta.get("image") or DEFAULT_IMAGE,
                    "video": meta.get("video") or "",
                    "description": meta.get("description") or "",
                    "status": meta.get("status") or "published",
                    "content": render_markdown_to_html(body),
                }

    fb_items = fetch_firebase_posts()
    if fb_items:
        for item in fb_items:
            if item.get("status") in ("hidden", "draft"):
                continue
            s = shorten_slug(item.get("slug") or item.get("id") or item.get("title") or "")
            if not s:
                continue
            item["slug"] = s
            merged_by_slug[s] = item

    items = list(merged_by_slug.values())
    items.sort(
        key=lambda p: (
            1 if (p.get("featured") or p.get("isFeatured") or p.get("pin")) else 0,
            str(p.get("date") or ""),
        ),
        reverse=True,
    )

    if fb_items and items:
        try:
            posts_path.write_text(json.dumps(items, ensure_ascii=False, indent=2), encoding="utf-8")
        except Exception:
            pass

    return items



STANDALONE_SCROLL_NAV_CSS = """
#xenowScrollNav {
    position: fixed;
    left: 0;
    top: 50%;
    transform: translateY(-50%);
    z-index: 100001;
    display: flex;
    flex-direction: column;
    width: 18px;
    border-radius: 0 6px 6px 0;
    border: 1px solid rgba(100, 116, 139, 0.32);
    border-left: none;
    background: rgba(241, 245, 249, 0.92);
    overflow: hidden;
    box-shadow: 1px 2px 7px rgba(15, 23, 42, 0.12);
    opacity: 0;
    visibility: hidden;
    pointer-events: none;
    transition: opacity 0.45s ease, visibility 0.45s ease;
}
#xenowScrollNav.is-visible {
    opacity: 1;
    visibility: visible;
    pointer-events: auto;
}
.xn-scroll-btn {
    width: 18px;
    height: 22px;
    border: none;
    border-radius: 0;
    background: transparent;
    color: #334155;
    display: flex;
    align-items: center;
    justify-content: center;
    cursor: pointer;
    padding: 0;
    -webkit-tap-highlight-color: transparent;
}
.xn-scroll-btn + .xn-scroll-btn {
    border-top: 1px solid rgba(100, 116, 139, 0.22);
}
.xn-scroll-btn:active {
    background: rgba(0, 102, 204, 0.14);
    color: #0066cc;
}
"""

STANDALONE_SCROLL_NAV_JS = """
<div id="xenowScrollNav" aria-label="Điều hướng cuộn trang">
  <button type="button" id="xnBtnUp" class="xn-scroll-btn" aria-label="Cuộn lên đầu trang">
    <svg width="9" height="9" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="m18 15-6-6-6 6"/></svg>
  </button>
  <button type="button" id="xnBtnDown" class="xn-scroll-btn" aria-label="Cuộn xuống cuối trang">
    <svg width="9" height="9" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="m6 9 6 6 6-6"/></svg>
  </button>
</div>
<script>
(function () {
  var nav = document.getElementById("xenowScrollNav");
  var btnUp = document.getElementById("xnBtnUp");
  var btnDown = document.getElementById("xnBtnDown");
  if (!nav || !btnUp || !btnDown) return;

  var hideTimer = null;
  var IDLE_MS = 1400;

  function getActiveScrollTarget() {
    var modal = document.getElementById("seoInfoModal");
    if (modal && window.getComputedStyle(modal).display !== "none") {
      var content = modal.querySelector(".seo-modal-content");
      if (content) {
        return {
          el: content,
          top: content.scrollTop,
          height: content.scrollHeight,
          client: content.clientHeight,
          toTop: function () { content.scrollTo({ top: 0, behavior: "smooth" }); },
          toBottom: function () { content.scrollTo({ top: content.scrollHeight, behavior: "smooth" }); }
        };
      }
    }
    var docEl = document.documentElement;
    var body = document.body;
    var top = window.scrollY || window.pageYOffset || docEl.scrollTop || body.scrollTop || 0;
    var height = Math.max(docEl.scrollHeight, body.scrollHeight);
    var client = window.innerHeight || docEl.clientHeight;
    return {
      el: window,
      top: top,
      height: height,
      client: client,
      toTop: function () { window.scrollTo({ top: 0, behavior: "smooth" }); },
      toBottom: function () { window.scrollTo({ top: height, behavior: "smooth" }); }
    };
  }

  function syncButtonStates(t) {
    var maxScroll = Math.max(0, t.height - t.client);
    btnUp.style.opacity = t.top > 24 ? "1" : "0.35";
    btnDown.style.opacity = t.top < maxScroll - 24 ? "1" : "0.35";
  }

  function showNavTemporarily() {
    var t = getActiveScrollTarget();
    if (t.height <= t.client + 40) {
      nav.classList.remove("is-visible");
      return;
    }
    syncButtonStates(t);
    nav.classList.add("is-visible");
    if (hideTimer) clearTimeout(hideTimer);
    hideTimer = setTimeout(function () {
      nav.classList.remove("is-visible");
    }, IDLE_MS);
  }

  btnUp.addEventListener("click", function (e) {
    e.stopPropagation();
    getActiveScrollTarget().toTop();
    showNavTemporarily();
  });

  btnDown.addEventListener("click", function (e) {
    e.stopPropagation();
    getActiveScrollTarget().toBottom();
    showNavTemporarily();
  });

  window.addEventListener("scroll", showNavTemporarily, { passive: true });
  window.addEventListener("touchmove", showNavTemporarily, { passive: true });
  window.addEventListener("wheel", showNavTemporarily, { passive: true });

  function bindModalScrollListeners() {
    var modal = document.getElementById("seoInfoModal");
    if (!modal || modal.dataset.xnScrollBound === "1") return;
    modal.dataset.xnScrollBound = "1";
    var content = modal.querySelector(".seo-modal-content");
    if (content) {
      content.addEventListener("scroll", showNavTemporarily, { passive: true });
      content.addEventListener("touchmove", showNavTemporarily, { passive: true });
      content.addEventListener("wheel", showNavTemporarily, { passive: true });
    }
    var obs = new MutationObserver(function () {
      if (window.getComputedStyle(modal).display !== "none") {
        setTimeout(showNavTemporarily, 90);
      } else {
        nav.classList.remove("is-visible");
      }
    });
    obs.observe(modal, { attributes: true, attributeFilter: ["style", "class"] });
  }

  // Bắt luôn cả trường hợp script nằm cuối body (DOMContentLoaded có thể đã qua hoặc chưa)
  bindModalScrollListeners();
  document.addEventListener("DOMContentLoaded", bindModalScrollListeners);

  // Dự phòng khi mở bài viết qua click/URL
  document.addEventListener("click", function () {
    var modal = document.getElementById("seoInfoModal");
    if (modal && window.getComputedStyle(modal).display !== "none") {
      bindModalScrollListeners();
      setTimeout(showNavTemporarily, 140);
    }
  }, true);
})();
</script>
"""


def render_post_page(post: dict, extracted_style: str, extracted_layout: str) -> str:
    slug = shorten_slug(post.get("slug") or post.get("title") or "")
    raw_title = clean_raw_escapes(post.get("title") or "Bài viết - XENOW.VN")
    title = html_lib.escape(raw_title)
    desc_raw = clean_raw_escapes(
        post.get("description")
        or f"{raw_title} - Dịch vụ di chuyển tiết kiệm XENOW.VN. Hotline: {PHONE_DISPLAY}."
    )
    desc = html_lib.escape(desc_raw[:160])
    image = html_lib.escape(post.get("image") or DEFAULT_IMAGE)
    date_str = html_lib.escape(post.get("date") or "")
    canonical = f"{BASE_URL}/{slug}/"
    raw_html = render_markdown_to_html(post.get("content") or post.get("body") or "")
    polished_html = polish_article_seo_html(raw_html, raw_title)
    content_html, video_block = inject_video_placeholders(polished_html, post.get("video") or "")
    date_text = f"📅 Ngày đăng: {date_str}" if date_str else ""
    combined_css = f"{extracted_style}\n{STANDALONE_POST_CSS}\n{STANDALONE_SCROLL_NAV_CSS}".strip()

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
        inner_post_html = re.sub(r'<h2\b([^>]*\bid="detailTitle"[^>]*)>', r'<h1\1>', inner_post_html, count=1)
        inner_post_html = re.sub(r'(<h1\b[^>]*\bid="detailTitle"[^>]*>[\s\S]*?)</h2>', r'\1</h1>', inner_post_html, count=1)
        inner_post_html = re.sub(
            r'(<h[12]\b[^>]*id="detailTitle"[^>]*>)[\s\S]*?(</h[12]>)',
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
"""

    return f"""<!DOCTYPE html>
<html lang="vi">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title} - XENOW.VN</title>
    <meta name="description" content="{desc}">
    <meta name="robots" content="index, follow">
    <link rel="canonical" href="{canonical}">
    <meta property="og:site_name" content="XENOW.VN">
    <meta property="og:type" content="article">
    <meta property="og:url" content="{canonical}">
    <meta property="og:title" content="{title}">
    <meta property="og:description" content="{desc}">
    <meta property="og:image" content="{image}">
    {build_post_schema_script(post, raw_title, desc_raw, canonical)}
    <meta name="theme-color" content="{THEME_COLOR}">
    <style id="instant-theme-style">
        html, body {{
            background-color: {THEME_COLOR} !important;
            background-image: {BG_GRADIENT} !important;
            background-attachment: fixed !important;
            background-repeat: no-repeat !important;
            background-size: cover !important;
            min-height: 100vh;
        }}
    </style>
    <script>
        (function() {{
            var bgCode = "{BG_GRADIENT}";
            var st = document.getElementById('instant-theme-style');
            if (st) st.innerHTML = "html, body {{ background-color: {THEME_COLOR} !important; background-image: " + bgCode + " !important; background-attachment: fixed !important; background-repeat: no-repeat !important; background-size: cover !important; min-height: 100vh; }}";
            document.documentElement.className = 'modern-gray';
            if (document.body) document.body.className = 'modern-gray';
        }})();
    </script>
    <style>
{combined_css}
    </style>
</head>
<body>
{body_html}
{STANDALONE_SCROLL_NAV_JS}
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
        sitemap_entries.append((slug, p.get("date") or ""))
        generated += 1

    write_sitemap(sitemap_entries)
    print(f"Generated {generated} clean post pages under <slug>/index.html and updated sitemap.xml")


if __name__ == "__main__":
    main()
