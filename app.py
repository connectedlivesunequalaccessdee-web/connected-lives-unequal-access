"""Home page: Connected Lives, Unequal Access.

The homepage introduces the website, its three research themes and the key
concepts, and links to the four additional pages.
"""
import streamlit as st

from components import (
    cards,
    footer,
    img,
    impact,
    section_header,
    setup,
    stat_strip,
)
from data.statistics import SITE_FACTS

setup("Home", "🌐")

# ---------------------------------------------------------------- Hero
st.markdown(
    """
<section class="hero" role="banner">
  <p class="eyebrow">Digital media · Access · Identity</p>
  <h1>Understanding the <em>Digital World</em> and Its Impact on Society.</h1>
  <p class="tagline">Explore how digital technologies influence access,
  communication, online communities and cultural identity.</p>
  <div class="hero-meta">
    <span>Research-based educational website</span>
    <span>The digital divide</span>
    <span>Facebook and Instagram</span>
    <span>Digital culture</span>
  </div>
</section>
""",
    unsafe_allow_html=True,
)

cta_left, cta_right, cta_space = st.columns([1.6, 1.45, 2.6], gap="small")
with cta_left:
    if st.button("Explore the research", type="primary", use_container_width=True):
        st.switch_page("pages/2_Digital_Divide.py")
with cta_right:
    if st.button("About this website", use_container_width=True):
        st.switch_page("pages/1_About.py")

st.write("")
stat_strip(SITE_FACTS)

# ---------------------------------------------------------- Introduction
st.write("")
section_header(
    "Introduction",
    "Digital media is now part of everyday life",
    "Digital technologies shape how people communicate, learn, work and belong. "
    "This website brings together the research from the Assignment 2 report and "
    "presents it as an accessible educational resource.",
)

intro_left, intro_right = st.columns(2, gap="large")
with intro_left:
    st.markdown(
        "Digital media influences everyday communication because messaging, "
        "social platforms and email have become ordinary ways of keeping in "
        "touch with family, friends and colleagues (Ytre-Arne, 2023). Access to "
        "information has also changed: news, public services, health guidance "
        "and learning materials increasingly move online, which means that the "
        "quality of a person's internet connection now shapes the quality of "
        "the information they can reach (Adejumobi and Aligwo, 2025)."
    )
    st.markdown(
        "Education and employment depend on digital access as well. Online "
        "coursework, virtual classrooms and e-recruitment place new demands on "
        "students and job seekers, and those without reliable devices or skills "
        "can be left behind (Greiman et al., 2025; Khan et al., 2026). Social "
        "relationships are maintained through platforms that allow people to "
        "share everyday moments, but those same platforms also reshape "
        "expectations about how often and in what way people should be present "
        "online (Manago and McKenzie, 2022)."
    )
with intro_right:
    st.markdown(
        img(
            "education-technology.jpg",
            "Students using laptops and digital learning materials in a shared study space",
        ),
        unsafe_allow_html=True,
    )
    st.markdown(
        "Cultural values and community participation are part of the same "
        "picture. Memes, viral trends and algorithmic recommendations "
        "circulate particular ideas about identity, success and belonging "
        "(Tabatabaei et al., 2025), while local communities use digital tools "
        "to organise, share knowledge and include members who might otherwise "
        "be isolated (Kovtoniuk et al., 2022)."
    )

# ------------------------------------------------------ Research themes
st.write("")
section_header(
    "Three research themes",
    "The three strands that organise this website",
    "Each theme corresponds to one of the main research areas of the "
    "assignment and to a page of this website.",
)

theme_items = [
    {
        "icon": "🌍",
        "tag": "Theme 01 · Digital Divide page",
        "title": "Digital Divide and Access",
        "text": "Unequal access to internet services, devices, affordability "
                "and digital literacy, and how these inequalities shape "
                "education, employment and social participation.",
    },
    {
        "icon": "💬",
        "tag": "Theme 02 · Social Networking page",
        "title": "Social Networking and Online Communities",
        "text": "How Facebook, Instagram and other platforms influence "
                "communication, relationships, community building and digital "
                "identity, including their positive and negative effects.",
    },
    {
        "icon": "🎭",
        "tag": "Theme 03 · Blog and Resources page",
        "title": "Cultural Change and Digital Identity",
        "text": "How digital media influences cultural values, memes, viral "
                "trends, online subcultures, globalisation and the way people "
                "understand themselves and others.",
    },
]

theme_cols = st.columns(3, gap="medium")
for column, item in zip(theme_cols, theme_items):
    with column:
        st.markdown(
            f'<div class="card"><div class="icon">{item["icon"]}</div>'
            f'<h3>{item["title"]}</h3><p>{item["text"]}</p>'
            f'<span class="tag">{item["tag"]}</span></div>',
            unsafe_allow_html=True,
        )
        with st.expander("Read more"):
            if item["title"].startswith("Digital Divide"):
                st.markdown(
                    "Digital inequality is not only a question of whether a "
                    "connection exists. It also involves device availability, "
                    "the cost of broadband, the skills needed to use online "
                    "services, and whether services are designed in ways that "
                    "people can actually use (Madi et al., 2026). The Digital "
                    "Divide page examines these dimensions in turn."
                )
            elif item["title"].startswith("Social Networking"):
                st.markdown(
                    "Social networking platforms connect people across "
                    "distance and support collaboration, but they also carry "
                    "risks such as misinformation, privacy problems and "
                    "harmful comparison (Darovanets, 2024; Manago and "
                    "McKenzie, 2022). The Social Networking page presents "
                    "both sides and compares Facebook with Instagram."
                )
            else:
                st.markdown(
                    "Digital culture is not separate from everyday culture. "
                    "Memes, trends and platform recommendations carry "
                    "values, jokes and assumptions about identity, and they "
                    "spread quickly across national borders (Nugraha et al., "
                    "2023; Gazi et al., 2024). The Blog and Resources page "
                    "explores this cultural dimension."
                )

# ---------------------------------------------------------- Key concepts
st.write("")
section_header(
    "Key concepts",
    "Seven ideas used throughout the website",
    "These concepts recur on every page and give the research a shared "
    "vocabulary.",
)

concept_items = [
    {"icon": "🔌", "title": "Digital access",
     "text": "The practical ability to reach the internet and the online "
             "services that depend on it."},
    {"icon": "🧠", "title": "Digital literacy",
     "text": "The skills needed to use digital tools critically, safely and "
             "confidently."},
    {"icon": "⚖️", "title": "Digital inequality",
     "text": "Uneven access to devices, connectivity, skills and services "
             "between social groups."},
    {"icon": "🗨️", "title": "Online communication",
     "text": "Everyday interaction through messaging, social platforms and "
             "shared digital spaces."},
    {"icon": "🪪", "title": "Digital identity",
     "text": "How people present themselves and are represented online."},
    {"icon": "🔄", "title": "Cultural transformation",
     "text": "Changes in values, habits and expectations produced by digital "
             "media."},
    {"icon": "🤝", "title": "Social inclusion",
     "text": "Whether people can take part in social, educational and civic "
             "life online."},
]
cards(concept_items, columns=4)

# ------------------------------------------------------ Key themes band
st.write("")
section_header(
    "Balance of evidence",
    "Opportunities and risks are discussed together",
    "The research is presented critically: digital media is neither wholly "
    "beneficial nor wholly harmful, and both sides are examined on each page.",
)
impact(
    [
        "Connecting family and friends across distance (Darovanets, 2024).",
        "Access to learning materials and online coursework (Greiman et al., 2025).",
        "Community building and information sharing in online groups (Kovtoniuk et al., 2022).",
        "Creative expression and participation in public conversation (Stasberger, 2023).",
    ],
    [
        "Misinformation and unverified content (Kravchenko et al., 2025).",
        "Privacy problems and online abuse (Manago and McKenzie, 2022).",
        "Echo chambers and algorithm-shaped exposure (Tabatabaei et al., 2025).",
        "Social comparison and pressure around digital identity (Stasberger, 2023).",
    ],
)

# ---------------------------------------------------- Explore the site
st.write("")
section_header(
    "Explore the website",
    "Four pages of research-based content",
    "Continue to the page that matches your interest. Every page uses the "
    "supplied research and includes a reference section.",
)

explore = [
    ("pages/1_About.py", "📘", "About",
     "The purpose of the website, its aim and objectives, the research scope, "
     "the target audience, the proposed capstone project impacts, and the eight "
     "design principles and seven elements of web design applied here."),
    ("pages/2_Digital_Divide.py", "🌍", "Digital Divide",
     "The meaning of the digital divide, socioeconomic and geographical "
     "disparities, the consequences for education, employment and social "
     "inclusion, and a critical evaluation of connectivity as a solution."),
    ("pages/3_Social_Networking.py", "💬", "Social Networking",
     "How Facebook and Instagram influence modern society, with positive and "
     "negative social impacts, communication and collaboration, identity and "
     "activism, and a direct platform comparison."),
    ("pages/4_Blog_Resources.py", "📰", "Blog and Resources",
     "Digital culture and changing values, memes and viral trends, "
     "globalisation and cultural identity, the future of digital media, and a "
     "filterable library of fifteen curated sources."),
]

explore_cols = st.columns(2, gap="medium")
for column, (path, icon, label, text) in zip(explore_cols, explore):
    with column:
        st.markdown(
            f'<div class="card"><div class="icon">{icon}</div>'
            f"<h3>{label}</h3><p>{text}</p></div>",
            unsafe_allow_html=True,
        )
        st.page_link(path, label=f"Open {label}")

st.write("")
footer()
