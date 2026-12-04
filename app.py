from html import escape
from pathlib import Path

import streamlit as st

from data import CERTS, EDUCATION, PROFILE, PROJECTS, SKILLS

ROOT = Path(__file__).parent
st.set_page_config(page_title=f"{PROFILE['name']} | Portfolio", page_icon="📊", layout="centered")


def read(rel: str) -> str:
    p = ROOT / rel
    return p.read_text(encoding="utf-8") if p.exists() else ""


def chips(items) -> str:
    return "".join(f'<span class="chip">{escape(i)}</span>' for i in items)


def html(s: str) -> None:
    st.markdown(s, unsafe_allow_html=True)


html(f"<style>{read('assets/style.css')}</style>")

html(
    '<nav class="nav"><a href="#about">About</a><a href="#projects">Projects</a>'
    '<a href="#skills">Skills</a><a href="#certs">Certifications</a>'
    '<a href="#education">Education</a><a href="#contact">Contact</a></nav>'
)

html(
    f'<section class="hero"><p class="name">{escape(PROFILE["name"])}</p>'
    f'<h1>{escape(PROFILE["headline"])}</h1>'
    f'<p class="tag">{escape(PROFILE["tagline"])}</p>'
    '<svg class="spark" viewBox="0 0 240 44" role="img" aria-label="Rising trend line">'
    '<polyline points="2,38 32,31 62,34 92,22 122,25 152,14 182,17 212,6"/>'
    '<circle cx="212" cy="6" r="5"/></svg></section>'
)

html('<div id="about" class="sec"></div>')
st.header("About")
st.markdown(read("content/about.md"))

html('<div id="projects" class="sec"></div>')
st.header("Projects")
for p in PROJECTS:
    html(
        f'<div class="proj"><h3>{escape(p["title"])}</h3>'
        f'<p class="meta">{escape(p["role"])}, {escape(p["period"])}</p>'
        f'<p>{escape(p["summary"])}</p>{chips(p["stack"])}</div>'
    )
    body = read(f"content/projects/{p['slug']}.md")
    if body:
        with st.expander("Read the details"):
            st.markdown(body)
    links = [(k, l) for k, l in (("Open live app", p["live"]), ("View code", p["repo"])) if l]
    for col, (label, url) in zip(st.columns(max(len(links), 1) + 2)[: len(links)], links):
        col.link_button(label, url)

html('<div id="skills" class="sec"></div>')
st.header("Skills")
for group, items in SKILLS.items():
    html(f'<div class="skillgrp">{escape(group)}</div>{chips(items)}')

html('<div id="certs" class="sec"></div>')
st.header("Certifications")
for title, issuer, when in CERTS:
    html(f'<div class="row"><span>{escape(title)}<small>{escape(issuer)}</small></span><span>{escape(when)}</span></div>')

html('<div id="education" class="sec"></div>')
st.header("Education")
for degree, school, when in EDUCATION:
    html(f'<div class="row"><span>{escape(degree)}<small>{escape(school)}</small></span><span>{escape(when)}</span></div>')

html('<div id="contact" class="sec"></div>')
st.header("Contact")
st.write("Hiring for a data analyst or data science internship? Email is the fastest way to reach me.")
cols = st.columns(4)
cols[0].link_button("Email me", f"mailto:{PROFILE['email']}")
cols[1].link_button("LinkedIn", PROFILE["linkedin"])
cols[2].link_button("GitHub", PROFILE["github"])
resume = ROOT / "assets" / "resume.pdf"
if resume.exists():
    cols[3].download_button("Download resume", resume.read_bytes(), file_name="Ansh_Kumar_Resume.pdf", mime="application/pdf")
if PROFILE["show_phone"]:
    st.write(f"Phone: {PROFILE['phone']}")

# html(f'<p class="foot">{escape(PROFILE["location"])}. Built with Python and Streamlit.</p>')