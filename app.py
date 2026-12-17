import base64
from io import BytesIO
from pathlib import Path
import streamlit as st

try:
    from PIL import Image, ImageOps
    HAS_PIL = True
except ImportError:
    HAS_PIL = False

st.set_page_config(
    page_title="Neha Rajendra Lokhande | Portfolio",
    page_icon="💻",
    layout="wide",
    initial_sidebar_state="collapsed",
)

BASE_DIR = Path(__file__).resolve().parent

MIME_MAP = {
    ".png": "image/png",
    ".jpg": "image/jpeg",
    ".jpeg": "image/jpeg",
    ".webp": "image/webp",
}


def find_asset_file(candidates: list[str]) -> tuple[Path | None, str]:
    search_dirs = [BASE_DIR, BASE_DIR / "assets"]
    for folder in search_dirs:
        if not folder.is_dir():
            continue
        for name in candidates:
            path = folder / name
            if path.is_file():
                return path, MIME_MAP.get(path.suffix.lower(), "image/jpeg")
    return None, "image/jpeg"


def file_to_data_uri(path: Path, mime_type: str) -> str:
    b64 = base64.b64encode(path.read_bytes()).decode("utf-8")
    return f"data:{mime_type};base64,{b64}"


def prepare_cropped_avatar_base64(path: Path, mime_type: str) -> tuple[str, str]:
    raw_bytes = path.read_bytes()
    if not HAS_PIL:
        return base64.b64encode(raw_bytes).decode("utf-8"), mime_type

    with Image.open(BytesIO(raw_bytes)) as img:
        img = ImageOps.exif_transpose(img).convert("RGB")
        w, h = img.size

        crop_left = int(w * 0.14)
        crop_right = int(w * 0.88)
        crop_top = int(h * 0.11)
        crop_bottom = int(h * 0.78)

        cropped = img.crop((crop_left, crop_top, crop_right, crop_bottom))

        cw, ch = cropped.size
        side = min(cw, ch)
        sq_left = max(0, (cw - side) // 2)
        sq_top = max(0, int((ch - side) * 0.15))
        if sq_top + side > ch:
            sq_top = max(0, ch - side)

        square = cropped.crop((sq_left, sq_top, sq_left + side, sq_top + side))
        square = square.resize((600, 600), Image.Resampling.LANCZOS)

        buf = BytesIO()
        square.save(buf, format="JPEG", quality=93, optimize=True)
        return base64.b64encode(buf.getvalue()).decode("utf-8"), "image/jpeg"


def find_profile_image() -> tuple[Path | None, str]:
    preferred_names = [
        "New Profile.jpeg",
        "New Profile.jpg",
        "new_profile.jpeg",
        "new_profile.jpg",
        "profile_pic.jpg",
        "profile_pic.jpeg",
        "profile_pic.png",
        "profile_pic.webp",
        "Neha Profile Pc.jpg",
        "neha_profile.jpg",
        "neha_profile.png",
    ]
    found, mime = find_asset_file(preferred_names)
    if found is not None:
        return found, mime

    for folder in [BASE_DIR, BASE_DIR / "assets"]:
        if not folder.is_dir():
            continue
        for file_path in sorted(folder.iterdir()):
            if file_path.is_file() and file_path.suffix.lower() in MIME_MAP:
                if any(token in file_path.stem.lower() for token in ("profile", "neha", "photo", "avatar")):
                    return file_path, MIME_MAP[file_path.suffix.lower()]

    return None, "image/jpeg"


def get_watermark_data_uri() -> str:
    preferred_names = [
        "image_3c7f4c.jpg",
        "image_3c7f4c.jpeg",
        "image_3c7f4c.png",
        "bg_wave.jpg",
        "bg_wave.png",
        "background.jpg",
        "background.png",
        "watermark.jpg",
        "watermark.jpeg",
        "watermark.png",
        "watermark.webp",
    ]
    found, mime = find_asset_file(preferred_names)
    if found is not None:
        return file_to_data_uri(found, mime)

    wave_paths = []
    for i in range(18):
        offset = i * 9
        wave_paths.append(
            f"<path d='M-40 {520 + offset * 0.4} "
            f"C 140 {470 + offset * 0.5}, 240 {340 + offset * 0.6}, 410 {430 + offset * 0.55} "
            f"C 580 {520 + offset * 0.5}, 690 {390 + offset * 0.65}, 860 {490 + offset * 0.55} "
            f"C 990 {565 + offset * 0.45}, 1030 {340 + offset * 0.5}, 960 {230 + offset * 0.4} "
            f"C 900 {135 + offset * 0.35}, 1110 {110 + offset * 0.3}, 1220 {-20 + offset * 0.25}' "
            f"stroke='#93c5fd' stroke-width='1.1' opacity='0.55'/>"
        )

    svg = (
        "<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 1200 650' fill='none'>"
        "<rect width='1200' height='650' fill='#ffffff'/>"
        f"{''.join(wave_paths)}"
        "</svg>"
    )
    encoded_svg = base64.b64encode(svg.encode("utf-8")).decode("utf-8")
    return f"data:image/svg+xml;base64,{encoded_svg}"


def render_shield_badges(badges: list[dict]) -> str:
    items_html = []
    for b in badges:
        alt_text = b["alt"]
        src_url = b["url"]
        items_html.append(
            f"<img src='{src_url}' alt='{alt_text}' class='shield-badge-img' loading='lazy' />"
        )
    return f"<div class='shield-strip'>{''.join(items_html)}</div>"


HERO_SHIELD_BADGES = [
    {
        "alt": "PYTHON",
        "url": "https://img.shields.io/badge/PYTHON-3776AB?style=for-the-badge&logo=python&logoColor=white",
    },
    {
        "alt": "SQL",
        "url": "https://img.shields.io/badge/SQL-4479A1?style=for-the-badge&logo=mysql&logoColor=white",
    },
    {
        "alt": "POWER BI",
        "url": "https://img.shields.io/badge/POWER%20BI-F2C811?style=for-the-badge&logo=powerbi&logoColor=111827",
    },
    {
        "alt": "MICROSOFT EXCEL",
        "url": "https://img.shields.io/badge/MICROSOFT%20EXCEL-217346?style=for-the-badge&logo=microsoftexcel&logoColor=white",
    },
    {
        "alt": "PANDAS",
        "url": "https://img.shields.io/badge/PANDAS-150458?style=for-the-badge&logo=pandas&logoColor=white",
    },
    {
        "alt": "NUMPY",
        "url": "https://img.shields.io/badge/NUMPY-013243?style=for-the-badge&logo=numpy&logoColor=white",
    },
    {
        "alt": "MATPLOTLIB",
        "url": "https://img.shields.io/badge/MATPLOTLIB-11557C?style=for-the-badge&logo=python&logoColor=white",
    },
    {
        "alt": "GIT",
        "url": "https://img.shields.io/badge/GIT-F05032?style=for-the-badge&logo=git&logoColor=white",
    },
    {
        "alt": "GITHUB",
        "url": "https://img.shields.io/badge/GITHUB-181717?style=for-the-badge&logo=github&logoColor=white",
    },
]

EXPERIENCE_ITEMS = [
    {
        "role": "💻 Web Development Intern",
        "org": "🏢 Ateion Pvt Ltd",
        "badge": "Internship 1",
        "period": "Jan 2026 – March 2026",
        "summary": (
            "Contributed to frontend UI development, responsive page layouts, Figma-to-code "
            "implementation, and GitHub branch workflows on the platform."
        ),
        "learning_label": "Key learning areas:",
        "highlights": [
            "🎨 Translating Figma UI designs into responsive frontend web pages",
            "🧩 Integrating new modules including GCO Photo Gallery, Experience a GCO Question, and Beyond a Score",
            "🌿 Managing Git branches, pull requests, and frontend deployments in a shared GitHub repository",
        ],
        "stack": ["React.js", "HTML5", "CSS3", "JavaScript", "Figma", "Git & GitHub"],
    },
    {
        "role": "🤖 Data Science with Generative AI Trainee",
        "org": "🏢 D-Tech Point",
        "badge": "Internship 2",
        "period": "December 2026 – Present",
        "summary": (
            "Hands-on training program focused on core data science workflows, exploratory analysis, "
            "machine learning fundamentals, and modern Generative AI concepts and applications."
        ),
        "learning_label": "Key learning areas:",
        "highlights": [
            "🧹 Data preparation, cleaning, and exploratory data analysis (EDA)",
            "📊 Statistical thinking, data manipulation, and visualization",
            "🧠 Supervised and unsupervised machine learning concepts",
            "✨ Generative AI fundamentals, prompt workflows, and practical AI applications",
        ],
        "stack": ["Python", "EDA", "Statistics", "Machine Learning", "Generative AI"],
    },
]

watermark_uri = get_watermark_data_uri()

st.markdown(
    f"""
<style>
[data-testid="stHeader"] {{
    background: transparent !important;
    height: 2.0rem !important;
}}
.stApp,
[data-testid="stAppViewContainer"] {{
    background-color: #f8fafc !important;
    background-image: url("{watermark_uri}") !important;
    background-repeat: no-repeat !important;
    background-position: center bottom !important;
    background-size: cover !important;
    background-attachment: fixed !important;
    background-blend-mode: multiply !important;
    color: #334155 !important;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Inter, sans-serif;
}}
.block-container {{
    padding-top: 1.55rem;
    padding-bottom: 2.5rem;
    max-width: 1180px;
}}
h1, h2, h3, h4 {{
    color: #0f172a !important;
    letter-spacing: -0.02em;
}}
p, li, span, div {{
    color: #334155;
}}
.brand-mark {{
    display: inline-flex;
    align-items: center;
    gap: 0.5rem;
    margin-top: 0.45rem;
    font-size: 1.15rem;
    font-weight: 700;
    color: #0f172a;
}}
.brand-code {{
    display: inline-block;
    padding: 0.16rem 0.48rem;
    border-radius: 6px;
    background: #eff6ff;
    color: #2563eb;
    font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
    font-size: 0.88rem;
    font-weight: 700;
    border: 1px solid #bfdbfe;
}}
@keyframes slideInLeftToRight {{
    0% {{
        opacity: 0;
        transform: translateX(-20px);
    }}
    100% {{
        opacity: 1;
        transform: translateX(0);
    }}
}}
.sidebar-profile-card {{
    background: #ffffff;
    border: 1px solid #e2e8f0;
    border-radius: 16px;
    padding: 1.6rem 1.4rem;
    box-shadow: 0 6px 20px rgba(15, 23, 42, 0.04);
    animation: slideInLeftToRight 0.55s cubic-bezier(0.22, 1, 0.36, 1) both;
}}
.avatar-wrap {{
    display: flex;
    justify-content: center;
    margin-bottom: 1.1rem;
}}
.profile-avatar {{
    width: 215px;
    height: 215px;
    object-fit: cover;
    object-position: 50% 15%;
    border-radius: 50%;
    border: 3px solid #2563eb;
    box-shadow: 0 8px 20px rgba(37, 99, 235, 0.14);
    transition: transform 0.25s ease;
}}
.profile-avatar:hover {{
    transform: scale(1.03);
}}
.profile-name {{
    font-size: 1.45rem;
    font-weight: 800;
    color: #0f172a;
    margin: 0 0 0.2rem 0;
    line-height: 1.25;
}}
.profile-handle {{
    font-size: 0.92rem;
    color: #64748b;
    margin: 0 0 0.9rem 0;
}}
.profile-role {{
    font-size: 0.94rem;
    font-weight: 600;
    color: #1e293b;
    margin: 0 0 0.65rem 0;
}}
.profile-meta {{
    font-size: 0.87rem;
    color: #475569;
    margin: 0.28rem 0;
    line-height: 1.45;
}}
.readme-panel {{
    background: #ffffff;
    border: 1px solid #e2e8f0;
    border-radius: 16px;
    padding: 1.85rem 2.1rem;
    box-shadow: 0 6px 20px rgba(15, 23, 42, 0.04);
    animation: slideInLeftToRight 0.65s cubic-bezier(0.22, 1, 0.36, 1) both;
}}
.doc-path {{
    font-size: 0.8rem;
    font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
    color: #64748b;
    padding-bottom: 0.65rem;
    margin-bottom: 1rem;
    border-bottom: 1px solid #e2e8f0;
}}
.hero-title {{
    font-size: 2.15rem !important;
    line-height: 1.2 !important;
    font-weight: 800 !important;
    margin: 0 0 0.5rem 0 !important;
    color: #0f172a !important;
}}
.hero-highlight {{
    color: #2563eb;
}}
.hero-tagline {{
    font-size: 1.04rem;
    font-weight: 600;
    color: #1e293b;
    margin-bottom: 0.7rem;
}}
.hero-subtitle {{
    font-size: 0.98rem;
    line-height: 1.65;
    color: #475569;
    margin-bottom: 1.15rem;
}}
.sub-block-title {{
    font-size: 1.08rem;
    font-weight: 700;
    color: #0f172a;
    margin: 1.15rem 0 0.65rem 0;
    padding-top: 0.85rem;
    border-top: 1px solid #e2e8f0;
}}
.shield-strip {{
    display: flex;
    flex-wrap: wrap;
    gap: 0.45rem;
    align-items: center;
    margin: 0.25rem 0 0.35rem 0;
}}
.shield-badge-img {{
    height: 28px;
    border-radius: 3px;
    transition: transform 0.16s ease, box-shadow 0.16s ease;
}}
.shield-badge-img:hover {{
    transform: translateY(-2px);
    box-shadow: 0 4px 10px rgba(15, 23, 42, 0.14);
}}
.badge-pill {{
    display: inline-block;
    padding: 0.26rem 0.72rem;
    margin: 0.18rem 0.32rem 0.18rem 0;
    border-radius: 999px;
    font-size: 0.78rem;
    font-weight: 600;
    color: #1d4ed8;
    background: #eff6ff;
    border: 1px solid #bfdbfe;
    transition: transform 0.18s ease, background-color 0.18s ease, border-color 0.18s ease;
}}
.badge-pill:hover {{
    transform: translateY(-1px);
    background: #dbeafe;
    border-color: #93c5fd;
}}
.exp-meta-row {{
    display: flex;
    flex-wrap: wrap;
    justify-content: space-between;
    align-items: center;
    gap: 0.4rem;
    margin-bottom: 0.5rem;
}}
.exp-org {{
    font-size: 0.94rem;
    font-weight: 700;
    color: #1e293b;
}}
.exp-period {{
    font-size: 0.82rem;
    font-weight: 600;
    color: #2563eb;
    background: #eff6ff;
    border: 1px solid #bfdbfe;
    padding: 0.16rem 0.55rem;
    border-radius: 999px;
}}
.exp-learning-heading {{
    font-size: 0.88rem;
    font-weight: 700;
    color: #0f172a;
    margin-top: 0.45rem;
    margin-bottom: 0.2rem;
}}
.exp-list {{
    margin: 0.25rem 0 0.75rem 1.15rem;
    padding: 0;
}}
.exp-list li {{
    margin-bottom: 0.28rem;
    font-size: 0.92rem;
    color: #334155;
}}
.about-bullets {{
    margin: 0.45rem 0 0.75rem 1.15rem;
    padding: 0;
}}
.about-bullets li {{
    margin-bottom: 0.3rem;
    font-size: 0.92rem;
    color: #334155;
}}
.tech-tag {{
    display: inline-block;
    padding: 0.24rem 0.65rem;
    margin: 0.2rem 0.28rem 0.2rem 0;
    border-radius: 7px;
    font-size: 0.8rem;
    font-weight: 500;
    color: #1e293b;
    background: #f1f5f9;
    border: 1px solid #e2e8f0;
    transition: transform 0.18s ease, border-color 0.18s ease, color 0.18s ease, background-color 0.18s ease;
}}
.tech-tag:hover {{
    transform: translateY(-1px);
    border-color: #3b82f6;
    background: #eff6ff;
    color: #1d4ed8;
}}
.skill-pill-blue {{
    display: inline-block;
    padding: 0.28rem 0.72rem;
    margin: 0.22rem 0.3rem 0.22rem 0;
    border-radius: 8px;
    font-size: 0.82rem;
    font-weight: 600;
    color: #1e3a8a;
    background: #eff6ff;
    border: 1px solid #bfdbfe;
    transition: transform 0.18s ease, background-color 0.18s ease, border-color 0.18s ease, box-shadow 0.18s ease;
}}
.skill-pill-blue:hover {{
    transform: translateY(-2px);
    background: #dbeafe;
    border-color: #2563eb;
    box-shadow: 0 4px 10px rgba(37, 99, 235, 0.12);
}}
.skill-pill-mint {{
    display: inline-block;
    padding: 0.28rem 0.72rem;
    margin: 0.22rem 0.3rem 0.22rem 0;
    border-radius: 8px;
    font-size: 0.82rem;
    font-weight: 600;
    color: #065f46;
    background: #ecfdf5;
    border: 1px solid #a7f3d0;
    transition: transform 0.18s ease, background-color 0.18s ease, border-color 0.18s ease, box-shadow 0.18s ease;
}}
.skill-pill-mint:hover {{
    transform: translateY(-2px);
    background: #d1fae5;
    border-color: #10b981;
    box-shadow: 0 4px 10px rgba(16, 185, 129, 0.12);
}}
.skill-pill-indigo {{
    display: inline-block;
    padding: 0.28rem 0.72rem;
    margin: 0.22rem 0.3rem 0.22rem 0;
    border-radius: 8px;
    font-size: 0.82rem;
    font-weight: 600;
    color: #3730a3;
    background: #eef2ff;
    border: 1px solid #c7d2fe;
    transition: transform 0.18s ease, background-color 0.18s ease, border-color 0.18s ease, box-shadow 0.18s ease;
}}
.skill-pill-indigo:hover {{
    transform: translateY(-2px);
    background: #e0e7ff;
    border-color: #4f46e5;
    box-shadow: 0 4px 10px rgba(79, 70, 229, 0.12);
}}
.focus-list {{
    margin: 0.25rem 0 0 1.15rem;
    padding: 0;
}}
.focus-list li {{
    margin-bottom: 0.35rem;
    font-size: 0.94rem;
    color: #334155;
}}
.info-card {{
    background: #ffffff;
    border: 1px solid #e2e8f0;
    border-top: 3px solid #3b82f6;
    border-radius: 14px;
    padding: 1.3rem 1.45rem;
    margin-bottom: 1rem;
    box-shadow: 0 4px 16px rgba(15, 23, 42, 0.035);
    animation: slideInLeftToRight 0.6s cubic-bezier(0.22, 1, 0.36, 1) both;
    transition: transform 0.24s cubic-bezier(0.22, 1, 0.36, 1), border-color 0.24s ease, box-shadow 0.24s ease;
}}
.info-card:hover {{
    transform: translateY(-3px);
    border-color: #93c5fd;
    border-top-color: #2563eb;
    box-shadow: 0 12px 24px rgba(15, 23, 42, 0.07);
}}
.project-card {{
    background: #ffffff;
    border: 1px solid #e2e8f0;
    border-top: 3px solid #3b82f6;
    border-radius: 14px;
    padding: 1.25rem 1.35rem;
    margin-bottom: 0.7rem;
    box-shadow: 0 4px 16px rgba(15, 23, 42, 0.04);
    animation: slideInLeftToRight 0.6s cubic-bezier(0.22, 1, 0.36, 1) both;
    transition: transform 0.26s cubic-bezier(0.22, 1, 0.36, 1), border-color 0.24s ease, box-shadow 0.26s ease;
    position: relative;
    z-index: 1;
}}
.project-card:hover {{
    transform: translateY(-5px) scale(1.022);
    border-color: #60a5fa;
    border-top-color: #2563eb;
    box-shadow: 0 18px 34px rgba(37, 99, 235, 0.14);
    z-index: 10;
}}
.project-thumb-frame {{
    width: 100%;
    height: 175px;
    border-radius: 10px;
    overflow: hidden;
    border: 1px solid #e2e8f0;
    background: #0f172a;
    margin: 0.55rem 0 0.8rem 0;
}}
.project-thumb-img {{
    width: 100%;
    height: 100%;
    object-fit: cover;
    object-position: top center;
    display: block;
    transition: transform 0.32s cubic-bezier(0.22, 1, 0.36, 1);
}}
.project-card:hover .project-thumb-img {{
    transform: scale(1.06);
}}
.project-thumb-placeholder {{
    width: 100%;
    height: 175px;
    border-radius: 10px;
    border: 1px dashed #cbd5e1;
    background: #f8fafc;
    display: flex;
    align-items: center;
    justify-content: center;
    color: #64748b;
    font-size: 0.84rem;
    margin: 0.55rem 0 0.8rem 0;
}}
.info-card h4,
.project-card h4 {{
    margin-bottom: 0.45rem !important;
    font-size: 1.08rem !important;
    font-weight: 700 !important;
}}
.delay-1 {{ animation-delay: 0.06s; }}
.delay-2 {{ animation-delay: 0.14s; }}
.delay-3 {{ animation-delay: 0.22s; }}
.skill-group-label {{
    font-size: 0.8rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    color: #2563eb;
    margin-top: 0.8rem;
    margin-bottom: 0.3rem;
}}
.detail-label {{
    color: #2563eb;
    font-weight: 700;
}}
.detail-subkey {{
    color: #0f172a;
    font-weight: 600;
}}
.section-header-wrap {{
    margin-top: 0.2rem;
    margin-bottom: 1rem;
}}
.section-kicker {{
    font-size: 0.75rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    color: #2563eb;
    margin-bottom: 0.2rem;
}}
.divider-line {{
    border: none;
    border-top: 1px solid #e2e8f0;
    margin: 2.2rem 0;
}}
.top-nav-link {{
    display: inline-block;
    margin-top: 0.62rem;
    padding: 0.25rem 0.5rem;
    border-radius: 6px;
    color: #0f172a !important;
    text-decoration: none;
    font-size: 0.92rem;
    font-weight: 700 !important;
    transition: color 0.18s ease, background-color 0.18s ease;
}}
.top-nav-link:hover {{
    color: #2563eb !important;
    background: #eff6ff;
}}
div.stDownloadButton > button,
div.stDownloadButton > button *,
div.stLinkButton > a,
div.stLinkButton > a * {{
    background-color: #2563eb !important;
    color: #ffffff !important;
    text-decoration: none !important;
}}
div.stDownloadButton > button,
div.stLinkButton > a {{
    border: 1px solid #3b82f6 !important;
    border-radius: 9px !important;
    font-weight: 600 !important;
    box-shadow: 0 3px 10px rgba(37, 99, 235, 0.18) !important;
    transition: background-color 0.18s ease, border-color 0.18s ease, transform 0.18s ease !important;
}}
div.stDownloadButton > button:hover,
div.stDownloadButton > button:hover *,
div.stLinkButton > a:hover,
div.stLinkButton > a:hover * {{
    background-color: #3b82f6 !important;
    border-color: #60a5fa !important;
    color: #ffffff !important;
}}
div.stDownloadButton > button:hover,
div.stLinkButton > a:hover {{
    transform: translateY(-1px);
}}
.footer-note {{
    text-align: center;
    color: #64748b;
    font-size: 0.85rem;
    padding-top: 0.5rem;
}}
@media (prefers-reduced-motion: reduce) {{
    .info-card, .project-card, .project-thumb-img, .sidebar-profile-card, .readme-panel, .profile-avatar, .badge-pill, .tech-tag, .skill-pill-blue, .skill-pill-mint, .skill-pill-indigo, .shield-badge-img, .top-nav-link {{
        animation: none !important;
        transition: none !important;
    }}
}}
</style>
""",
    unsafe_allow_html=True,
)


def section_heading(kicker: str, title: str):
    st.markdown(
        f"<div class='section-header-wrap'>"
        f"<div class='section-kicker'>{kicker}</div>"
        f"<h2 style='margin: 0;'>{title}</h2>"
        f"</div>",
        unsafe_allow_html=True,
    )


# --- Top Navigation Bar ---
nav_cols = st.columns([2.7, 0.9, 1.05, 0.9, 1.0, 1.25, 0.95])
with nav_cols[0]:
    st.markdown(
        "<div class='brand-mark'><span class='brand-code'>&lt;/&gt;</span><span>Neha Lokhande</span></div>",
        unsafe_allow_html=True,
    )
with nav_cols[1]:
    st.markdown("<a class='top-nav-link' href='#about'>About</a>", unsafe_allow_html=True)
with nav_cols[2]:
    st.markdown("<a class='top-nav-link' href='#experience'>Experience</a>", unsafe_allow_html=True)
with nav_cols[3]:
    st.markdown("<a class='top-nav-link' href='#skills'>Skills</a>", unsafe_allow_html=True)
with nav_cols[4]:
    st.markdown("<a class='top-nav-link' href='#projects'>Projects</a>", unsafe_allow_html=True)
with nav_cols[5]:
    st.markdown("<a class='top-nav-link' href='#achievements'>Achievements</a>", unsafe_allow_html=True)
with nav_cols[6]:
    st.markdown("<a class='top-nav-link' href='#contact'>Contact</a>", unsafe_allow_html=True)

st.markdown("<hr class='divider-line' style='margin: 0.35rem 0 0.45rem 0;'>", unsafe_allow_html=True)

# --- 1st Page Layout: Left Profile Column + Right Overview/README Column ---
first_left, first_right = st.columns([1.05, 1.85], vertical_alignment="top")

with first_left:
    img_path, mime_type = find_profile_image()
    if img_path is not None:
        b64_img, final_mime = prepare_cropped_avatar_base64(img_path, mime_type)
        avatar_html = (
            f"<div class='avatar-wrap'>"
            f"<img src='data:{final_mime};base64,{b64_img}' alt='Neha Rajendra Lokhande' class='profile-avatar' />"
            f"</div>"
        )
    else:
        avatar_html = (
            "<div class='avatar-wrap' style='padding: 1rem; border: 1px dashed #cbd5e1; border-radius: 12px;'>"
            "<span style='font-size: 0.85rem; color: #64748b;'>Add New Profile.jpeg to display photo</span>"
            "</div>"
        )

    st.markdown(
        f"<div class='sidebar-profile-card'>"
        f"{avatar_html}"
        f"<p class='profile-name'>Neha Lokhande</p>"
        f"<p class='profile-handle'>NehaRajendraLokhande • 9.50 CGPA</p>"
        f"<p class='profile-role'>B.E. Information Technology Graduate</p>"
        f"<p class='profile-meta'>📍 Pune / Maharashtra, India</p>"
        f"<p class='profile-meta'>✉️ lokhandeneha2010@gmail.com</p>"
        f"</div>",
        unsafe_allow_html=True,
    )

    st.markdown("<div style='height: 0.65rem;'></div>", unsafe_allow_html=True)
    st.link_button("GitHub Profile", "https://github.com/NehaLokhande874", use_container_width=True)
    st.markdown("<div style='height: 0.35rem;'></div>", unsafe_allow_html=True)
    st.link_button("LinkedIn Profile", "https://www.linkedin.com/in/neha-lokhande-0887a025b", use_container_width=True)
    st.markdown("<div style='height: 0.35rem;'></div>", unsafe_allow_html=True)
    resume_path = BASE_DIR / "Neha_Lokhande_Resume.pdf"
    if resume_path.is_file():
        st.download_button(
            label="Download Resume (PDF)",
            data=resume_path.read_bytes(),
            file_name="Neha_Lokhande_Resume.pdf",
            mime="application/pdf",
            use_container_width=True,
        )
    else:
        st.caption("Add `Neha_Lokhande_Resume.pdf` in project folder for direct download.")

with first_right:
    shields_html = render_shield_badges(HERO_SHIELD_BADGES)
    st.markdown(
        f"<div class='readme-panel'>"
        f"<div class='doc-path'>portfolio / overview.md</div>"
        f"<div style='margin-bottom: 0.55rem;'>"
        f"<span class='badge-pill'>Full-Stack &amp; Data Analytics</span>"
        f"<span class='badge-pill'>BE IT Topper • 9.50 CGPA</span>"
        f"<span class='badge-pill'>2x Intern Experience</span>"
        f"<span class='badge-pill'>Open to Opportunities</span>"
        f"</div>"
        f"<h1 class='hero-title'>Hi 👋 I'm <span class='hero-highlight'>Neha Lokhande</span></h1>"
        f"<p class='hero-tagline'>Software Developer &amp; Aspiring Data Analyst | Python • SQL • Power BI • Web Apps</p>"
        f"<p class='hero-subtitle'>"
        f"I am an Information Technology graduate and class topper (9.50 CGPA) with two internship "
        f"experiences, building practical full-stack web applications and turning structured datasets "
        f"into clear, actionable insights using Python, SQL, Excel, and Power BI."
        f"</p>"
        f"<div class='sub-block-title' style='margin-top: 0.5rem; padding-top: 0.75rem;'>🛠️ Tech Stack</div>"
        f"{shields_html}"
        f"<div class='sub-block-title'>Currently Focusing On</div>"
        f"<ul class='focus-list'>"
        f"<li>Building full-stack tools and analytics apps such as <strong>NanoLink</strong>, <strong>SkillRadar</strong>, and <strong>Student Performance Prediction</strong>.</li>"
        f"<li>Deepening skills in <strong>SQL query analysis</strong>, <strong>Power BI modeling &amp; DAX</strong>, <strong>EDA</strong>, and <strong>Data Science with Gen AI</strong>.</li>"
        f"<li>Preparing for software development and data analytics roles with hands-on projects.</li>"
        f"</ul>"
        f"</div>",
        unsafe_allow_html=True,
    )


def render_about_section():
    st.markdown("<hr class='divider-line' id='about'>", unsafe_allow_html=True)
    section_heading("Profile", "About Me")

    dev_tags = "".join(
        f"<span class='tech-tag'>{t}</span>"
        for t in ["Python", "Flask", "React.js", "PostgreSQL", "REST APIs"]
    )
    data_tags = "".join(
        f"<span class='tech-tag'>{t}</span>"
        for t in ["SQL", "Pandas & NumPy", "Power BI & DAX", "EDA", "Gen AI"]
    )

    about_cols = st.columns(2)
    with about_cols[0]:
        st.markdown(
            f"<div class='info-card delay-1' style='margin-bottom: 0;'>"
            f"<span class='badge-pill'>Builder Track</span>"
            f"<h4 style='margin-top: 0.55rem;'>💻 Software Development</h4>"
            f"<p style='margin-bottom: 0.45rem;'>B.E. IT class topper (9.50 CGPA) focused on clean web apps, APIs, and persistent data storage.</p>"
            f"<ul class='about-bullets'>"
            f"<li>Web Dev Intern at <strong>Ateion Pvt Ltd</strong> building responsive React UI &amp; GCO modules</li>"
            f"<li>Creator of deployed apps including <strong>NanoLink</strong> and <strong>Student Performance Prediction</strong></li>"
            f"</ul>"
            f"<div>{dev_tags}</div>"
            f"</div>",
            unsafe_allow_html=True,
        )

    with about_cols[1]:
        st.markdown(
            f"<div class='info-card delay-2' style='margin-bottom: 0;'>"
            f"<span class='badge-pill'>Analytical Track</span>"
            f"<h4 style='margin-top: 0.55rem;'>📊 Data Analytics &amp; Gen AI</h4>"
            f"<p style='margin-bottom: 0.45rem;'>Turning raw datasets into clear trends, visual dashboards, and practical AI-assisted workflows.</p>"
            f"<ul class='about-bullets'>"
            f"<li><strong>Data Science with Gen AI Trainee</strong> at <strong>D-Tech Point</strong> covering EDA, stats, ML &amp; Gen AI</li>"
            f"<li>Hands-on analytics work on <strong>IPL</strong> match/delivery data and <strong>House Price</strong> datasets</li>"
            f"</ul>"
            f"<div>{data_tags}</div>"
            f"</div>",
            unsafe_allow_html=True,
        )


def render_experience_section():
    st.markdown("<hr class='divider-line' id='experience'>", unsafe_allow_html=True)
    section_heading("Internships", "Experience")

    delay_classes = ["delay-1", "delay-2"]
    exp_cols = st.columns(2)
    for idx, item in enumerate(EXPERIENCE_ITEMS[:2]):
        with exp_cols[idx]:
            delay_cls = delay_classes[idx % len(delay_classes)]
            highlights_html = "".join(f"<li>{h}</li>" for h in item["highlights"])
            stack_html = "".join(f"<span class='tech-tag'>{t}</span>" for t in item["stack"])
            st.markdown(
                f"<div class='info-card {delay_cls}' style='margin-bottom: 0;'>"
                f"<span class='badge-pill'>{item['badge']}</span>"
                f"<h4 style='margin-top: 0.55rem; margin-bottom: 0.25rem !important;'>{item['role']}</h4>"
                f"<div class='exp-meta-row'>"
                f"<span class='exp-org'>{item['org']}</span>"
                f"<span class='exp-period'>🗓️ {item['period']}</span>"
                f"</div>"
                f"<p style='margin-bottom: 0.35rem;'>{item['summary']}</p>"
                f"<div class='exp-learning-heading'>📚 {item['learning_label']}</div>"
                f"<ul class='exp-list'>{highlights_html}</ul>"
                f"<div>{stack_html}</div>"
                f"</div>",
                unsafe_allow_html=True,
            )


def render_skills_section():
    st.markdown("<hr class='divider-line' id='skills'>", unsafe_allow_html=True)
    section_heading("Capabilities", "Technical Skills")

    def render_subgroups(groups: list[tuple[str, list[str]]], pill_class: str) -> str:
        html_blocks = []
        for label, items in groups:
            tags = "".join(f"<span class='{pill_class}'>{item}</span>" for item in items)
            html_blocks.append(
                f"<div class='skill-group-label'>{label}</div><div>{tags}</div>"
            )
        return "".join(html_blocks)

    dev_groups = render_subgroups(
        [
            ("Frontend", ["HTML5", "CSS3", "JavaScript", "React.js"]),
            ("Backend", ["Python", "Core Java", "REST APIs", "Gunicorn"]),
            ("Frameworks", ["Flask", "Node.js", "Express.js", "Streamlit"]),
        ],
        "skill-pill-blue",
    )

    analytics_groups = render_subgroups(
        [
            ("Data & ML", ["Python", "Pandas", "NumPy", "Scikit-learn", "Joblib", "EDA"]),
            ("BI & Spreadsheets", ["Power BI (DAX, Power Query)", "Microsoft Excel"]),
            ("Visualization", ["Matplotlib", "Seaborn", "Streamlit"]),
        ],
        "skill-pill-mint",
    )

    db_tools_groups = render_subgroups(
        [
            ("Databases", ["SQL", "PostgreSQL (Neon)", "MySQL", "SQLite", "MongoDB"]),
            (
                "Cloud Deployment & Tools",
                ["Render", "Vercel", "Streamlit Community Cloud", "Git & GitHub", "VS Code", "Jupyter Notebook"],
            ),
        ],
        "skill-pill-indigo",
    )

    col_a, col_b = st.columns(2)
    with col_a:
        st.markdown(
            f"<div class='info-card delay-1'>"
            f"<span class='badge-pill'>Builder Track</span>"
            f"<h4 style='margin-top: 0.5rem; margin-bottom: 0.2rem;'>💻 Software Development Skills</h4>"
            f"<p style='font-size: 0.88rem; color: #475569; margin-bottom: 0.4rem;'>Frontend, backend, frameworks, and web engineering.</p>"
            f"{dev_groups}"
            f"</div>",
            unsafe_allow_html=True,
        )
    with col_b:
        st.markdown(
            f"<div class='info-card delay-2'>"
            f"<span class='badge-pill'>Analytical Track</span>"
            f"<h4 style='margin-top: 0.5rem; margin-bottom: 0.2rem;'>📊 Data &amp; Analytics Skills</h4>"
            f"<p style='font-size: 0.88rem; color: #475569; margin-bottom: 0.4rem;'>Data cleaning, statistical analysis, BI dashboards, and ML.</p>"
            f"{analytics_groups}"
            f"</div>",
            unsafe_allow_html=True,
        )

    st.markdown(
        f"<div class='info-card delay-3'>"
        f"<span class='badge-pill'>Infrastructure</span>"
        f"<h4 style='margin-top: 0.5rem; margin-bottom: 0.2rem;'>🗄️ Databases &amp; Cloud Deployment</h4>"
        f"<p style='font-size: 0.88rem; color: #475569; margin-bottom: 0.4rem;'>Relational/NoSQL storage, cloud hosting, and version control.</p>"
        f"{db_tools_groups}"
        f"</div>",
        unsafe_allow_html=True,
    )


fullstack_projects = [
    {
        "title": "NanoLink — URL Shortener & Click Analytics",
        "stack": ["Flask", "Python", "PostgreSQL (Neon)", "SQLite", "Gunicorn", "Render"],
        "summary": "Full-stack URL shortener with Base62 short codes, custom aliases, admin access, and real-time click tracking.",
        "preview_candidates": ["image_84eb21.png", "nanolink_ui.png", "nanolink.png"],
        "problem": "Long URLs are clunky to share and track, and lightweight web apps often lose stored links or click counts across restarts and redeploys.",
        "solution": "Built a Flask-based URL shortener backed by Neon PostgreSQL in production with a local SQLite fallback so link records and analytics remain persistent.",
        "tech_categories": {
            "Frontend": "HTML5, CSS3, JavaScript",
            "Backend": "Python, REST APIs, Gunicorn",
            "Frameworks": "Flask",
            "Databases": "PostgreSQL (Neon), SQLite",
            "Cloud Deployment": "Render, Git & GitHub",
        },
        "features": [
            "Base62 short code generation and custom aliases (1–15 characters)",
            "Instant URL redirection with real-time click tracking",
            "Hashed admin login with session cookies and visitor link history",
            "JSON endpoints for programmatic link handling",
        ],
        "live_url": "https://nanolink-qod6.onrender.com",
        "github_url": "https://github.com/NehaLokhande874/NanoLink",
    },
    {
        "title": "SkillRadar — Interview Prep & Skill-Gap App",
        "stack": ["Streamlit", "Python", "Pandas", "NumPy", "Matplotlib"],
        "summary": "Interactive interview preparation application featuring Technical, PI, and HR practice and skill-gap auditing.",
        "preview_candidates": ["image_914ae1.jpg", "skillradar_ui.jpg", "skillradar_ui.png", "skillradar.jpg", "skillradar.png"],
        "problem": "Freshers often prepare for interviews without a clear round-by-round structure or an easy way to spot weak skill areas.",
        "solution": "Built an interactive Streamlit web app that organizes interview practice across rounds and helps track skill readiness.",
        "tech_categories": {
            "Frontend": "Streamlit UI components",
            "Backend": "Python, Pandas, NumPy, Matplotlib",
            "Frameworks": "Streamlit",
            "Databases": "Session state & structured tabular data",
            "Cloud Deployment": "Streamlit Community Cloud, Git & GitHub",
        },
        "features": [
            "Structured Technical, PI, and HR practice rounds",
            "Skill-gap auditing to highlight readiness gaps",
            "Guided practice answer drafting in an interactive UI",
        ],
        "live_url": None,
        "github_url": None,
    },
]

analytics_projects = [
    {
        "title": "IPL Match & Player Performance Analysis",
        "stack": ["Python", "SQL", "Power BI", "Excel"],
        "summary": "Analytics project covering IPL seasons, matches, and ball-by-ball deliveries with interactive Power BI visuals.",
        "preview_candidates": ["image_88de6c.png", "ipl_dashboard.png", "ipl_dashboard.jpg", "ipl.png"],
        "problem": "Multi-season match and ball-by-ball delivery datasets are large and raw, making team, venue, and player patterns hard to read at a glance.",
        "solution": "Cleaned and modeled the datasets using Power Query and Excel, then created interactive Power BI dashboards with DAX metrics for clear visual analysis.",
        "tech_categories": {
            "Frontend": "Power BI interactive dashboards",
            "Backend": "Python, Pandas, NumPy, Power Query, DAX, Microsoft Excel",
            "Frameworks": "Power BI Desktop",
            "Databases": "SQL / structured analytical tables",
            "Cloud Deployment": "Git & GitHub",
        },
        "features": [
            "Multi-season data cleaning and relational modeling",
            "Win-rate and toss-impact breakdowns",
            "Venue performance comparisons and batting/bowling KPIs",
        ],
        "live_url": None,
        "github_url": "https://github.com/NehaLokhande874/ipl-data-analysis-powerbi",
    },
    {
        "title": "Student Performance Prediction Web App",
        "stack": ["Streamlit", "Python", "Pandas", "Scikit-learn", "Matplotlib"],
        "summary": "Interactive Streamlit web application predicting student academic performance from study and academic inputs.",
        "preview_candidates": ["image_86ce67.png", "student_app_ui.png", "gradescope_ui.png", "student_app.png"],
        "problem": "Waiting until final exam results makes it hard to spot academic risks early based on study habits and prior scores.",
        "solution": "Trained a Scikit-learn prediction model in Python and wrapped it inside an interactive Streamlit web app for instant what-if testing.",
        "tech_categories": {
            "Frontend": "Streamlit interactive interface",
            "Backend": "Python, Pandas, NumPy, Scikit-learn, Joblib, Matplotlib, Seaborn",
            "Frameworks": "Streamlit",
            "Databases": "Dataset / CSV-backed preprocessing pipeline",
            "Cloud Deployment": "Streamlit Community Cloud, Git & GitHub",
        },
        "features": [
            "Data preprocessing and model inference pipeline",
            "Interactive academic and study-habit input controls",
            "Real-time grade predictions and exploratory visual charts",
        ],
        "live_url": "https://student-performance-prediction-neha.streamlit.app",
        "github_url": "https://github.com/NehaLokhande874/student-performance-prediction",
    },
    {
        "title": "House Price Analysis & Market Trend Study",
        "stack": ["Python", "Pandas", "NumPy", "Matplotlib"],
        "summary": "Exploratory data analysis project examining real estate pricing drivers, distributions, and outliers.",
        "preview_candidates": ["house_price_eda.png", "house_price.png", "house_price.jpg"],
        "problem": "Real estate datasets often include missing values, inconsistent formatting, and extreme outliers that distort pricing trends across locations.",
        "solution": "Performed end-to-end exploratory data analysis in Python to clean records, identify outliers, and examine key price drivers.",
        "tech_categories": {
            "Frontend": "Matplotlib visual charts",
            "Backend": "Python, Pandas, NumPy",
            "Frameworks": "Jupyter Notebook",
            "Databases": "Tabular dataset (CSV)",
            "Cloud Deployment": "Git & GitHub",
        },
        "features": [
            "Missing-value handling and data format standardization",
            "Statistical outlier detection across housing records",
            "Price distribution and location trend visualizations",
        ],
        "live_url": None,
        "github_url": "https://github.com/NehaLokhande874/house-price-analysis-eda",
    },
]


def render_project_cards(project_list: list[dict], badge_label: str):
    delay_classes = ["delay-1", "delay-2", "delay-3"]
    for idx in range(0, len(project_list), 2):
        row_cols = st.columns(2)
        for col_idx, proj in enumerate(project_list[idx : idx + 2]):
            with row_cols[col_idx]:
                delay_cls = delay_classes[(idx + col_idx) % len(delay_classes)]
                tags_html = "".join(f"<span class='tech-tag'>{t}</span>" for t in proj["stack"])

                asset_path, asset_mime = find_asset_file(proj.get("preview_candidates", []))
                if asset_path is not None:
                    data_uri = file_to_data_uri(asset_path, asset_mime)
                    thumb_html = (
                        f"<div class='project-thumb-frame'>"
                        f"<img src='{data_uri}' alt='{proj['title']} preview' class='project-thumb-img' />"
                        f"</div>"
                    )
                else:
                    thumb_html = (
                        "<div class='project-thumb-placeholder'>"
                        "Add project screenshot to display preview"
                        "</div>"
                    )

                st.markdown(
                    f"<div class='project-card {delay_cls}'>"
                    f"<span class='badge-pill'>{badge_label}</span>"
                    f"<h4 style='margin-top: 0.55rem;'>{proj['title']}</h4>"
                    f"{thumb_html}"
                    f"<p style='margin-bottom: 0.65rem;'>{proj['summary']}</p>"
                    f"<div style='margin-bottom: 0.25rem;'>{tags_html}</div>"
                    f"</div>",
                    unsafe_allow_html=True,
                )
                with st.expander("Project Details & Link"):
                    st.markdown(
                        f"<p style='margin-bottom: 0.5rem;'><span class='detail-label'>Problem Statement:</span> {proj['problem']}</p>"
                        f"<p style='margin-bottom: 0.5rem;'><span class='detail-label'>Solution:</span> {proj['solution']}</p>",
                        unsafe_allow_html=True,
                    )

                    stack_lines = "".join(
                        f"<li><span class='detail-subkey'>{k}:</span> {v}</li>"
                        for k, v in proj["tech_categories"].items()
                    )
                    st.markdown(
                        f"<div style='margin-bottom: 0.5rem;'><span class='detail-label'>Tech Stack Used:</span>"
                        f"<ul style='margin: 0.25rem 0 0.5rem 1.2rem;'>{stack_lines}</ul></div>",
                        unsafe_allow_html=True,
                    )

                    feature_lines = "".join(f"<li>{item}</li>" for item in proj["features"])
                    st.markdown(
                        f"<div style='margin-bottom: 0.75rem;'><span class='detail-label'>Special Features:</span>"
                        f"<ul style='margin: 0.25rem 0 0.4rem 1.2rem;'>{feature_lines}</ul></div>",
                        unsafe_allow_html=True,
                    )

                    live_url = proj.get("live_url")
                    github_url = proj.get("github_url")
                    if live_url and github_url:
                        b_left, b_right = st.columns(2)
                        with b_left:
                            st.link_button("Live Project", live_url, use_container_width=True)
                        with b_right:
                            st.link_button("GitHub Repo", github_url, use_container_width=True)
                    elif live_url:
                        st.link_button("Live Project", live_url, use_container_width=True)
                    elif github_url:
                        st.link_button("GitHub Repo", github_url, use_container_width=True)
                    else:
                        st.caption("Repository link coming soon.")


def render_projects_section():
    st.markdown("<hr class='divider-line' id='projects'>", unsafe_allow_html=True)
    section_heading("Selected Work", "Projects")

    st.markdown("### Full-Stack & Software Projects")
    render_project_cards(fullstack_projects, "Full-Stack / Software")

    st.markdown("### Data & Analytics Projects")
    render_project_cards(analytics_projects, "Data & Analytics")


def render_achievements_section():
    st.markdown("<hr class='divider-line' id='achievements'>", unsafe_allow_html=True)
    section_heading("Milestones", "Achievements & Activities")
    a1, a2, a3 = st.columns(3)

    with a1:
        st.markdown(
            "<div class='info-card delay-1'>"
            "<h4>Academic Topper</h4>"
            "<p style='margin-bottom: 0;'>Ranked 1st in B.E. Information Technology with a 9.50 CGPA.</p>"
            "</div>",
            unsafe_allow_html=True,
        )

    with a2:
        st.markdown(
            "<div class='info-card delay-2'>"
            "<h4>Smart India Hackathon</h4>"
            "<p style='margin-bottom: 0;'>3rd Rank at Mauli College (Sep 2025); led a 5-member prototype team.</p>"
            "</div>",
            unsafe_allow_html=True,
        )

    with a3:
        st.markdown(
            "<div class='info-card delay-3'>"
            "<h4>Volleyball &amp; Leadership</h4>"
            "<p style='margin-bottom: 0;'>University volleyball player, IGNITE 1st rank, and T&amp;P cell volunteer.</p>"
            "</div>",
            unsafe_allow_html=True,
        )


def render_contact_section():
    st.markdown("<hr class='divider-line' id='contact'>", unsafe_allow_html=True)
    section_heading("Connect", "Get In Touch")

    st.markdown(
        "<div class='info-card delay-1' style='margin-bottom: 0;'>"
        "<h4>Direct Contact</h4>"
        "<p><strong>Email:</strong> lokhandeneha2010@gmail.com</p>"
        "<p><strong>Phone:</strong> +91 89750 89673</p>"
        "<p style='margin-bottom: 0;'><strong>Location:</strong> Pune / Maharashtra, India</p>"
        "</div>",
        unsafe_allow_html=True,
    )


render_about_section()
render_experience_section()
render_skills_section()
render_projects_section()
render_achievements_section()
render_contact_section()

st.markdown("<hr class='divider-line' style='margin-top: 2.5rem; margin-bottom: 1rem;'>", unsafe_allow_html=True)
st.markdown("<p class='footer-note'>© 2026 Neha Rajendra Lokhande • Built with Streamlit</p>", unsafe_allow_html=True)
