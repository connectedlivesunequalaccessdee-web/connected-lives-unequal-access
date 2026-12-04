"""Shared layout, styling and presentation helpers for the website.

Every page imports :func:`setup`, which applies the custom stylesheet, builds the
consistent top navigation and stores the hero image as a data URI so the site keeps
working offline and produces no broken image links.
"""
from __future__ import annotations

import base64
import functools
from pathlib import Path

import streamlit as st

BASE_DIR = Path(__file__).resolve().parent
IMAGES_DIR = BASE_DIR / "assets" / "images"

NAV = [
    ("app.py", "Home", "🏠"),
    ("pages/1_About.py", "About", "📘"),
    ("pages/2_Digital_Divide.py", "Digital Divide", "🌍"),
    ("pages/3_Social_Networking.py", "Social Networking", "💬"),
    ("pages/4_Blog_Resources.py", "Blog and Resources", "📰"),
]


@functools.lru_cache(maxsize=16)
def image_data_uri(filename: str) -> str:
    """Return a local asset as a data URI so no image link can break."""
    path = IMAGES_DIR / filename
    encoded = base64.b64encode(path.read_bytes()).decode("ascii")
    mime = "png" if path.suffix.lower() == ".png" else "jpeg"
    return f"data:image/{mime};base64,{encoded}"


def img(filename: str, alt: str, klass: str = "media-img") -> str:
    return (
        f'<img src="{image_data_uri(filename)}" alt="{alt}" '
        f'class="{klass}" loading="lazy" />'
    )


def _css() -> str:
    return (BASE_DIR / "style.css").read_text(encoding="utf-8")


def setup(page_title: str, page_icon: str = "🌐") -> None:
    """Configure the page, inject the stylesheet and draw the top navigation."""
    st.set_page_config(
        page_title=f"{page_title} | Connected Lives, Unequal Access",
        page_icon=page_icon,
        layout="wide",
        initial_sidebar_state="collapsed",
    )
    st.markdown(f"<style>{_css()}</style>", unsafe_allow_html=True)
    st.markdown(
        "<style>:root { --hero-image: url('"
        + image_data_uri("hero-network1.jpg")
        + "'); }</style>",
        unsafe_allow_html=True,
    )
    navbar()


def navbar() -> None:
    cols = st.columns([1.5, 0.6, 0.64, 1.06, 1.38, 1.42, 0.2], gap="small")
    cols[0].markdown(
        '<div class="nav-brand">Connected Lives'
        "<span>Unequal Access</span></div>",
        unsafe_allow_html=True,
    )
    for col, (path, label, icon) in zip(cols[1:6], NAV):
        with col:
            st.page_link(path, label=label, icon=icon)
    st.markdown('<div class="nav-rule"></div>', unsafe_allow_html=True)


def section_header(kicker: str, title: str, lede: str = "") -> None:
    lede_html = f'<p class="lede">{lede}</p>' if lede else ""
    st.markdown(
        f'<div class="section-head"><p class="kicker">{kicker}</p>'
        f"<h2>{title}</h2>{lede_html}</div>",
        unsafe_allow_html=True,
    )


def page_hero(kicker: str, title: str, subtitle: str) -> None:
    st.markdown(
        f'<div class="page-hero"><p class="eyebrow">{kicker}</p>'
        f"<h1>{title}</h1><p>{subtitle}</p></div>",
        unsafe_allow_html=True,
    )


def cards(items, columns: int = 3, accent: bool = False) -> None:
    cls = "card accent" if accent else "card"
    parts = []
    for item in items:
        tag = f'<span class="tag">{item["tag"]}</span>' if item.get("tag") else ""
        parts.append(
            f'<div class="{cls}"><div class="icon">{item.get("icon", "◆")}</div>'
            f'<h3>{item["title"]}</h3><p>{item["text"]}</p>{tag}</div>'
        )
    st.markdown(
        f'<div class="card-grid cols-{columns}">{"".join(parts)}</div>',
        unsafe_allow_html=True,
    )


def stat_strip(items) -> None:
    blocks = "".join(
        f'<div class="stat"><strong>{value}</strong><span>{label}</span></div>'
        for value, label in items
    )
    st.markdown(f'<div class="stat-strip">{blocks}</div>', unsafe_allow_html=True)


def impact(pro, con, pro_title="Positive impacts", con_title="Risks and criticisms") -> None:
    def lis(values):
        return "".join(f"<li>{value}</li>" for value in values)

    st.markdown(
        f'<div class="impact"><div class="panel pro"><h4>{pro_title}</h4>'
        f"<ul>{lis(pro)}</ul></div>"
        f'<div class="panel con"><h4>{con_title}</h4><ul>{lis(con)}</ul></div></div>',
        unsafe_allow_html=True,
    )


def compare_table(columns, rows) -> None:
    head = "".join(f"<th>{column}</th>" for column in columns)
    body = ""
    for row in rows:
        dimension, values = row[0], row[1:]
        cells = "".join(
            f'<td data-label="{columns[index + 1]}">{value}</td>'
            for index, value in enumerate(values)
        )
        body += f'<tr><th scope="row">{dimension}</th>{cells}</tr>'
    st.markdown(
        '<div class="compare-wrap"><table class="compare"><thead><tr>'
        f"{head}</tr></thead><tbody>{body}</tbody></table></div>",
        unsafe_allow_html=True,
    )


def diagram(title: str, note: str, tiers, caption: str,
            label: str = "", legend=None) -> None:
    """Render a qualitative explanatory diagram; it shows no measured values."""
    cards = "".join(
        f'<div class="tier"><p class="tier-group">{tier["group"]}</p>'
        f'<p class="tier-access">{tier["access"]}</p>'
        f'<p class="tier-conditions">{tier["conditions"]}</p>'
        f'<p class="tier-use">{tier["participation"]}</p></div>'
        for tier in tiers
    )
    legend_html = ""
    if legend:
        legend_html = (
            f'<div class="access-scale"><span>{legend[0]}</span>'
            '<span class="scale-line"></span>'
            f'<span>{legend[1]}</span></div>'
        )
    flag_html = f'<p class="fig-flag">{label}</p>' if label else ""
    st.markdown(
        f'<div class="figure"><p class="fig-title">{title}</p>{flag_html}'
        f'<p class="fig-note">{note}</p>{legend_html}'
        f'<div class="tiers">{cards}</div>'
        f'<p class="fig-caption">{caption}</p></div>',
        unsafe_allow_html=True,
    )


def footer() -> None:
    columns = st.columns(5)
    for column, (path, label) in zip(columns, [(p, l) for p, l, _ in NAV]):
        with column:
            st.page_link(path, label=label)
    st.markdown(
        '<div class="site-footer">'
        '<div><p class="brand">Connected Lives, Unequal Access'
        "<span>Digital media, access and identity</span></p>"
        "<p>An educational website examining how digital media shapes access, "
        "relationships, communities and cultural identity.</p></div>"
        "<div><h5>Purpose</h5><p>University Lab 2 website development project. "
        "The content supports digital inclusion, digital literacy and responsible "
        "online participation.</p></div>"
        "<div><h5>Information</h5><p>Built with Python and Streamlit. "
        "© 2026 Connected Lives, Unequal Access. Educational use only.</p></div>"
        "</div>",
        unsafe_allow_html=True,
    )


def _citation(entry) -> str:
    """Build the citation line, using only fields that are actually supplied."""
    bits = []
    if entry.get("article_title"):
        bits.append(f'{entry["article_title"]}.')
    if entry.get("journal"):
        source = f'<em>{entry["journal"]}</em>'
        if entry.get("volume"):
            source += f', {entry["volume"]}'
        if entry.get("issue"):
            source += f'({entry["issue"]})'
        if entry.get("pages"):
            source += f', {entry["pages"]}'
        bits.append(source + ".")
    text = f'<strong>{entry["author"]} ({entry["year"]}).</strong>'
    return (text + " " + " ".join(bits)).strip()


def reference_list(entries, note: str = "") -> None:
    """Render references, flagging any detail that is not yet supplied."""
    items = []
    for entry in entries:
        doi_link = ""
        if entry.get("doi_url"):
            doi_link = (
                f' <a class="ref-doi" href="{entry["doi_url"]}" '
                f'target="_blank" rel="noopener noreferrer">'
                f'https://doi.org/{entry["doi"]}</a>.'
            )
        flag = (
            f'<p class="ref-flag">{entry["pending"]}</p>'
            if entry.get("pending")
            else '\n<p class="ref-ok">Complete reference, entered from the '
            'Assignment 2 reference list.</p>'
        )
        items.append(
            f'<li><p class="ref-text">{_citation(entry)}{doi_link}</p>'
            f'<p class="ref-used">Cited on the {entry["used_on"]}.</p>{flag}</li>'
        )
    intro = f'<p class="ref-intro">{note}</p>' if note else ""
    st.markdown(
        intro + '<ol class="ref-list">' + "".join(items) + "</ol>",
        unsafe_allow_html=True,
    )


def resource_card(item) -> str:
    """Return the HTML for one curated resource card in the library."""
    pending = (
        f'<span class="rc-pending">{item["pending"]}</span>'
        if item.get("pending")
        else ""
    )
    return (
        f'<div class="resource"><span class="rc-cat">{item["category"]}</span>'
        f'<h3>{item["title"]}</h3>'
        f'<p class="rc-meta">{item["publisher"]} &middot; {item["used_on"]}</p>'
        f'<p class="rc-desc">{item["description"]}</p>{pending}'
        f'<a class="rc-link" href="{item["url"]}" target="_blank" '
        f'rel="noopener noreferrer">{item["link_label"]} &nearr;</a></div>'
    )
