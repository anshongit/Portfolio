from html import escape
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

from data import CERTS, EDUCATION, PROFILE, PROJECTS, SKILLS

ROOT = Path(__file__).parent
st.set_page_config(
    page_title=f"{PROFILE['name']} | Portfolio",
    page_icon="📊",
    layout="centered",
    initial_sidebar_state="expanded",
)


def read(rel: str) -> str:
    p = ROOT / rel
    return p.read_text(encoding="utf-8") if p.exists() else ""


def chips(items) -> str:
    return "".join(f'<span class="chip">{escape(i)}</span>' for i in items)


def html(s: str) -> None:
    st.markdown(s, unsafe_allow_html=True)


html(f"<style>{read('assets/style.css')}</style>")

NAV = [
    ("home", "Home"),
    ("about", "About"),
    ("projects", "Projects"),
    ("skills", "Skills"),
    ("certs", "Certifications"),
    ("education", "Education"),
    ("contact", "Contact"),
]

# ---------- sidebar ----------
with st.sidebar:
    links = "".join(
        f'<a href="#{i}" target="_self"{" class=active" if i == "home" else ""}>{escape(label)}</a>'
        for i, label in NAV
    )
    html(
        f'<div class="brand"><div class="brand-name">{escape(PROFILE["name"])}</div>'
        '<div class="brand-role">Data analytics, Python and UI/UX</div></div>'
        f'<nav class="side-nav" aria-label="Sections">{links}</nav>'
        '<div class="side-links">'
        f'<a href="{PROFILE["github"]}" target="_blank" rel="noopener">GitHub</a>'
        f'<a href="{PROFILE["linkedin"]}" target="_blank" rel="noopener">LinkedIn</a>'
        f'<a href="mailto:{PROFILE["email"]}">Email</a></div>'
    )

# ---------- home ----------
html(
    f'<section id="home" class="hero"><p class="name">{escape(PROFILE["name"])}</p>'
    f'<h1>{escape(PROFILE["headline"])}</h1>'
    f'<p class="tag">{escape(PROFILE["tagline"])}</p>'
    '<svg class="spark" viewBox="0 0 240 44" role="img" aria-label="Rising trend line">'
    '<polyline points="2,38 32,31 62,34 92,22 122,25 152,14 182,17 212,6"/>'
    '<circle cx="212" cy="6" r="5"/></svg>'
    '<p><a class="btn" href="#projects" target="_self">See my projects</a></p></section>'
)

# ---------- about ----------
html('<div class="gap"></div>')
st.header("About", anchor="about")
st.markdown(read("content/about.md"))

# ---------- projects ----------
html('<div class="gap"></div>')
st.header("Projects", anchor="projects")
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
    plinks = [(k, l) for k, l in (("Open live app", p["live"]), ("View code", p["repo"])) if l]
    for col, (label, url) in zip(st.columns(max(len(plinks), 1) + 2)[: len(plinks)], plinks):
        col.link_button(label, url)

# ---------- skills ----------
html('<div class="gap"></div>')
st.header("Skills", anchor="skills")
for group, items in SKILLS.items():
    html(f'<div class="skillgrp">{escape(group)}</div>{chips(items)}')

# ---------- certifications ----------
html('<div class="gap"></div>')
st.header("Certifications", anchor="certs")
for title, issuer, when in CERTS:
    html(f'<div class="row"><span>{escape(title)}<small>{escape(issuer)}</small></span><span>{escape(when)}</span></div>')

# ---------- education ----------
html('<div class="gap"></div>')
st.header("Education", anchor="education")
for degree, school, when in EDUCATION:
    html(f'<div class="row"><span>{escape(degree)}<small>{escape(school)}</small></span><span>{escape(when)}</span></div>')

# ---------- contact ----------
html('<div class="gap"></div>')
st.header("Contact", anchor="contact")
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

html(f'<p class="foot">{escape(PROFILE["location"])}. Built with Python and Streamlit.</p><div class="endspace"></div>')

# ---------- highlight the current section in the sidebar while scrolling ----------
components.html(
    """<script>
setTimeout(function(){try{
  var d=window.parent.document;
  var links=[].slice.call(d.querySelectorAll('.side-nav a'));
  var main=d.querySelector('[data-testid="stMain"]')||d.querySelector('section.main');
  if(!links.length||!main)return;
  function update(){
    var cur=links[0];
    links.forEach(function(a){
      var el=d.getElementById(a.getAttribute('href').slice(1));
      if(el&&el.getBoundingClientRect().top<180)cur=a;
    });
    links.forEach(function(a){a.classList.toggle('active',a===cur);});
  }
  main.addEventListener('scroll',update,{passive:true});update();
}catch(e){}},400);
</script>""",
    height=0,
)