import base64
import json
from html import escape
from pathlib import Path

import streamlit as st

from data import CERTS, EDUCATION, METRICS, PROFILE, PROJECTS, SKILLS

ROOT = Path(__file__).parent
st.set_page_config(page_title=f"{PROFILE['name']} | Portfolio", page_icon="🪐", layout="wide", initial_sidebar_state="auto")


def read(rel: str) -> str:
    p = ROOT / rel
    return p.read_text(encoding="utf-8") if p.exists() else ""


def html(s: str) -> None:
    st.markdown(s, unsafe_allow_html=True)


def tags(items) -> str:
    return "".join(f'<span class="tag">{escape(i)}</span>' for i in items)


def image_data_uri(rel: str) -> str:
    image = base64.b64encode((ROOT / rel).read_bytes()).decode("ascii")
    return f"data:image/png;base64,{image}"


html(f"<style>{read('assets/style.css')}</style>")

ICONS = {
    "GitHub": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12"/></svg>',
    "LinkedIn": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M20.447 20.452h-3.554v-5.569c0-1.328-.027-3.037-1.852-3.037-1.853 0-2.136 1.445-2.136 2.939v5.667H9.351V9h3.414v1.561h.046c.477-.9 1.637-1.85 3.37-1.85 3.601 0 4.267 2.37 4.267 5.455v6.286zM5.337 7.433c-1.144 0-2.063-.926-2.063-2.065 0-1.138.92-2.063 2.063-2.063 1.14 0 2.064.925 2.064 2.063 0 1.139-.925 2.065-2.064 2.065zm1.782 13.019H3.555V9h3.564v11.452zM22.225 0H1.771C.792 0 0 .774 0 1.729v20.542C0 23.227.792 24 1.771 24h20.451C23.2 24 24 23.227 24 22.271V1.729C24 .774 23.2 0 22.222 0h.003z"/></svg>',
    "Email": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg>',
}
SOCIAL = [("GitHub", PROFILE["github"]), ("LinkedIn", PROFILE["linkedin"]), ("Email", f"mailto:{PROFILE['email']}")]
pills = '<div class="pills">' + "".join(
    f'<a class="pill" href="{escape(u, quote=True)}" target="_blank" rel="noopener noreferrer">'
    f'{ICONS[n]}{escape(n)}</a>' for n, u in SOCIAL
) + "</div>"

resume = ROOT / "assets" / "Ansh_Kumar_Resume_v2.pdf"


def resume_button(key: str) -> None:
    if resume.exists():
        st.download_button("View resume", resume.read_bytes(), file_name="Ansh_Kumar_Resume.pdf", mime="application/pdf", key=key)


# ---------- sidebar navigation ----------
initials = "".join(w[0] for w in PROFILE["name"].split()).upper()
nav_items = (
    ("Overview", "top", "overview"),
    ("Projects", "projects", "projects"),
    ("Skills", "skills", "skills"),
    ("Credentials", "credentials", "credentials"),
    ("Contact", "contact", "contact"),
)
nav_icons = {
    "overview": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m3 10 9-7 9 7"/><path d="M5 9v12h14V9M9 21v-7h6v7"/></svg>',
    "projects": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="3" width="7" height="7" rx="1.5"/><rect x="14" y="3" width="7" height="7" rx="1.5"/><rect x="3" y="14" width="7" height="7" rx="1.5"/><rect x="14" y="14" width="7" height="7" rx="1.5"/></svg>',
    "skills": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 19V5m0 14h17"/><path d="m7 15 4-4 3 2 6-7"/><path d="M16 6h4v4"/></svg>',
    "credentials": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 3h12a2 2 0 0 1 2 2v16l-8-4-8 4V5a2 2 0 0 1 2-2Z"/><path d="M9 8h6m-6 4h6"/></svg>',
    "contact": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg>',
}
nav_links = "".join(
    f'<a class="portfolio-nav-link" href="#{escape(target, quote=True)}">'
    f'<span class="portfolio-nav-icon" aria-hidden="true">{nav_icons[icon]}</span>'
    f'<span class="portfolio-nav-label">{escape(label)}</span></a>'
    for label, target, icon in nav_items
)
stack_pills = "".join(
    f'<span class="portfolio-stack-pill">{escape(item)}</span>'
    for item in ("Python", "SQL", "Tableau", "BigQuery", "PyTorch")
)
sidebar_social_links = [
    ("GitHub", PROFILE["github"], ICONS["GitHub"], True),
    ("LinkedIn", PROFILE["linkedin"], ICONS["LinkedIn"], True),
    ("Email", f'mailto:{PROFILE["email"]}', ICONS["Email"], False),
]
with st.sidebar:
    html(
        '<div class="portfolio-sidebar-main">'
        f'<a class="portfolio-brand" href="#top" aria-label="{escape(PROFILE["name"])} — overview">'
        f'<span class="portfolio-monogram" aria-hidden="true">{escape(initials)}</span>'
        '<span class="portfolio-brand-copy"><span class="portfolio-brand-label">PORTFOLIO</span>'
        f'<span class="portfolio-brand-name">{escape(PROFILE["name"])}</span></span></a>'
        '<p class="portfolio-nav-heading">Explore</p>'
        f'<nav class="portfolio-nav" aria-label="Portfolio sections">{nav_links}</nav>'
        '<div class="portfolio-stack"><p class="portfolio-stack-heading">Tech stack</p>'
        f'<div class="portfolio-stack-pills">{stack_pills}</div></div>'
    )
    with st.container(key="portfolio-sidebar-bottom"):
        with st.container(key="portfolio-action-row"):
            action_columns = st.columns(4 if resume.exists() else 3, gap="small")
            for index, (label, url, icon, new_tab) in enumerate(sidebar_social_links):
                attributes = ' target="_blank" rel="noopener noreferrer"' if new_tab else ""
                with action_columns[index]:
                    html(
                        f'<a class="portfolio-action-link" href="{escape(url, quote=True)}" '
                        f'aria-label="{escape(label, quote=True)}" title="{escape(label, quote=True)}"{attributes}>'
                        f'{icon}<span class="portfolio-sr-only">{escape(label)}</span></a>'
                    )
            if resume.exists():
                with action_columns[3]:
                    st.download_button(
                        "Resume PDF",
                        resume.read_bytes(),
                        file_name="Ansh_Kumar_Resume.pdf",
                        mime="application/pdf",
                        icon=":material/download:",
                        help="Download resume PDF",
                        key="sidebar_resume",
                        use_container_width=True,
                    )
        html(
            '<div class="portfolio-sidebar-footer"><span class="portfolio-status-dot" aria-hidden="true"></span>'
            '<span><span class="portfolio-status-title">Open to opportunities</span>'
            '<span class="portfolio-status-detail">Data analyst · Data science</span></span></div>'
        )

# ---------- hero ----------
def render_analysis_animation() -> None:
    animation = json.loads(read("assets/data-analysis.json"))
    animation_json = json.dumps(animation, separators=(",", ":"), ensure_ascii=True).replace("</", "<\\/")
    player_html = (
        "<!doctype html><html><head><meta charset='utf-8'><style>"
        "html,body{width:100%;height:100%;margin:0;background:transparent;overflow:hidden}"
        "body{display:grid;place-items:center}"
        "#animation{width:min(100%,380px);aspect-ratio:1}"
        "#animation svg{width:100%;height:100%}"
        "</style></head><body><div id='animation'></div>"
        f"<script type='application/json' id='animation-data'>{animation_json}</script>"
        "<script src='https://cdnjs.cloudflare.com/ajax/libs/bodymovin/5.12.2/lottie.min.js'></script>"
        "<script>"
        "const prefersReducedMotion=window.matchMedia('(prefers-reduced-motion: reduce)').matches;"
        "const player=lottie.loadAnimation({container:document.getElementById('animation'),"
        "renderer:'svg',loop:!prefersReducedMotion,autoplay:!prefersReducedMotion,"
        "animationData:JSON.parse(document.getElementById('animation-data').textContent)});"
        "if(prefersReducedMotion)player.goToAndStop(0,true);"
        "</script></body></html>"
    )
    st.iframe(
        player_html,
        height=400,
        tab_index=-1,
        alt="Animated illustration of data analysis and chart exploration",
    )


hero_copy, hero_art = st.columns([1.5, 1], vertical_alignment="center")
with hero_copy:
    html(
        f'<section id="top" class="hero"><p>{escape(PROFILE["name"])}</p><p class="eyebrow">{escape(PROFILE["role"])}</p>'
        f'<h1>{escape(PROFILE["headline"])}</h1><p class="aspiration">{escape(PROFILE["aspiration"])}</p>'
        f'<p class="bio">{escape(PROFILE["bio"])}</p></section>'
    )
    resume_button("dl_hero")
with hero_art:
    render_analysis_animation()

# ---------- projects ----------
html('<h2 id="projects" class="sec">Projects</h2>')

def render_project(p, featured: bool = False) -> None:
    acts = ""
    if p["live"]:
        acts += f'<a class="act primary" href="{p["live"]}" target="_blank" rel="noopener">Live Demo</a>'
    if p["repo"]:
        acts += f'<a class="act" href="{p["repo"]}" target="_blank" rel="noopener">GitHub Repo</a>'
    if p.get("design"):
        acts += f'<a class="act primary" href="{p["design"]}" target="_blank" rel="noopener">View Design</a>'
    actions = f'<div class="acts">{acts}</div>' if acts else ""
    featured_class = " featured" if featured else ""
    preview = ""
    if featured and p.get("preview"):
        preview = (
            f'<img class="featured-preview" src="{image_data_uri(p["preview"])}" '
            f'alt="{escape(p["title"])} app showing education costs, loan affordability, and repayment charts">'
        )
    highlights = p.get("highlights", [])
    highlight_list = "".join(f"<li>{escape(item)}</li>" for item in highlights)
    highlight_block = (
        f'<div class="project-highlights"><h4>Highlights</h4><ul>{highlight_list}</ul></div>'
        if highlight_list else ""
    )
    html(
        f'<article class="card pcard{featured_class}"><div class="pmeta"><span class="mono">{escape(p["period"])}</span>'
        f'<span class="badge">{escape(p["metric"])}</span></div><h3>{escape(p["title"])}</h3>'
        f'<p class="prob"><b>Problem</b>{escape(p["problem"])}</p>'
        f'<p class="prob"><b>Impact</b>{escape(p["result"])}</p>'
        f'{preview}{highlight_block}<div>{tags(p["stack"])}</div>{actions}</article>'
    )
    body = read(f"content/projects/{p['slug']}.md")
    if body:
        with st.expander("Read the details"):
            st.markdown(body)


with st.container(key="project-grid"):
    for i, project in enumerate(PROJECTS):
        with st.container(key=f"project-{project['slug']}"):
            render_project(project, featured=i == 0)

# ---------- skills (bento) ----------
def skill_tile(g: str) -> str:
    return f'<div class="tile span2"><h4>{escape(g)}</h4>{tags(SKILLS[g])}</div>'


def metric_tile(i: int) -> str:
    n, label = METRICS[i]
    return f'<div class="tile metric"><div class="num mono">{escape(n)}</div><div class="mlabel">{escape(label)}</div></div>'


bento = [skill_tile("Languages"), metric_tile(0), metric_tile(1), skill_tile("Data & ML"),
         skill_tile("Web & Mobile"), skill_tile("Tools & Cloud"), metric_tile(2), metric_tile(3)]
html('<h2 id="skills" class="sec">Skills</h2><div class="bento">' + "".join(bento) + "</div>")

# ---------- credentials ----------
def rows(items) -> str:
    return "".join(
        f'<div class="row"><span>{escape(a)}<small>{escape(b)}</small></span><span class="mono">{escape(c)}</span></div>'
        for a, b, c in items
    )


html(
    '<h2 id="credentials" class="sec">Credentials</h2><div class="cred">'
    f'<div class="card"><h4>Certifications</h4>{rows(CERTS)}</div>'
    f'<div class="card"><h4>Education</h4>{rows(EDUCATION)}</div></div>'
)

# ---------- contacts ----------
html('<h2 id="contact" class="sec">Contact</h2>')
st.write("Hiring for a data analyst or data science internship? Email is the fastest way to reach me.")
html(pills)
if PROFILE["show_phone"]:
    st.write(f"Phone: {PROFILE['phone']}")

# html(f'<p class="foot">{escape(PROFILE["location"])}. Built with Python and Streamlit.</p>')