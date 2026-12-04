"""Content page 3: Digital Culture, Viral Trends and Global Connections.

Covers Part C of the research and hosts the curated, filterable resource library.
"""
import streamlit as st

from components import (
    cards,
    footer,
    img,
    impact,
    page_hero,
    reference_list,
    resource_card,
    section_header,
    setup,
)
from data.resources import CATEGORIES, RESOURCES

setup("Blog and Resources", "📰")

page_hero(
    "Content page 3 · Part C of the research",
    "Digital Culture, Viral Trends and Global Connections",
    "How digital media changes cultural values, how memes and viral trends "
    "spread meaning, how globalisation reshapes cultural identity, and where "
    "digital participation may go next.",
)

# ------------------------------------- A. Digital media and cultural values
st.write("")
section_header(
    "Digital media and changing cultural values",
    "Culture is negotiated in public, in real time",
    "Digital media does not simply reflect cultural values; it also circulates, "
    "rewards and normalises particular ways of living.",
)

culture_left, culture_right = st.columns([1.05, 0.95], gap="large")
with culture_left:
    st.markdown(
        "Cultural values are shared beliefs about what matters, what is "
        "acceptable and how people should behave. Digital platforms influence "
        "those beliefs by making some behaviours highly visible and others "
        "invisible. When a lifestyle is shown repeatedly in feeds and "
        "recommendations, it begins to look ordinary, and expectations shift "
        "accordingly (Nugraha et al., 2023)."
    )
    st.markdown(
        "Influencer culture is a clear example. Creators present a curated "
        "version of daily life, including homes, travel, parenting and work, "
        "and their audiences compare their own lives with that presentation. "
        "Because recommendations are personalised, these expectations are "
        "distributed unevenly: different users receive different versions of "
        "what a normal life looks like, shaped by what they have previously "
        "engaged with (Tabatabaei et al., 2025)."
    )
    st.markdown(
        "Digital identity develops within this environment. People express "
        "values through the content they share, and those expressions become "
        "part of how they are understood by others. Cultural expression "
        "therefore becomes both more public and more measurable, which creates "
        "new opportunities for recognition and new pressures towards "
        "conformity (Stasberger, 2023)."
    )
with culture_right:
    st.markdown(
        img(
            "viral-culture.jpg",
            "Collage of phone screens showing memes, short videos and trending content",
        ),
        unsafe_allow_html=True,
    )

st.write("")
cards(
    [
        {"icon": "🧭", "title": "Cultural values",
         "text": "Shared beliefs about acceptable behaviour are reinforced by "
                 "repeated exposure online."},
        {"icon": "💭", "title": "Beliefs and attitudes",
         "text": "Content that circulates widely can shift what audiences "
                 "consider normal or desirable."},
        {"icon": "🏡", "title": "Lifestyle change",
         "text": "Curated lifestyles presented online reshape everyday "
                 "expectations and aspirations."},
        {"icon": "🌟", "title": "Influencer culture",
         "text": "Creators act as cultural intermediaries between brands, "
                 "platforms and audiences."},
        {"icon": "🪪", "title": "Digital identity",
         "text": "Identity is expressed and judged through visible online "
                 "content."},
        {"icon": "⚙️", "title": "Algorithmic recommendation",
         "text": "Ranking systems decide which cultural models become widely "
                 "seen."},
    ],
    columns=3,
)

# ------------------------------------------- B. Memes and viral trends
st.write("")
section_header(
    "Memes and viral trends",
    "Shared humour, shared criticism, shared risk",
    "Memes and viral trends are among the most visible forms of digital "
    "culture, and they carry both creative and harmful potential.",
)

meme_left, meme_right = st.columns([0.95, 1.05], gap="large")
with meme_left:
    st.markdown(
        img(
            "social-networking.jpg",
            "Smartphones connected by light threads representing shared online content",
        ),
        unsafe_allow_html=True,
    )
with meme_right:
    st.markdown(
        "A digital meme is a piece of content, often an image with text, that is "
        "copied, remixed and shared across platforms. Its meaning depends on "
        "context and repetition: a meme can express humour, criticism or "
        "solidarity, and it can be adapted quickly by different communities. "
        "Viral videos and online challenges work in a similar way, spreading "
        "through imitation rather than through institutions (Nugraha et al., "
        "2023)."
    )
    st.markdown(
        "Memes can act as social criticism, allowing audiences to comment on "
        "politics, inequality or everyday frustration in a form that is easy to "
        "share. They also build internet subcultures, where shared references "
        "create a sense of belonging and a shared vocabulary. Creative "
        "expression through remixing is a genuine cultural practice, not simply "
        "noise (Kravchenko et al., 2025)."
    )

impact(
    [
        "Digital humour that builds shared vocabulary and belonging.",
        "Social criticism that circulates quickly and reaches wide audiences.",
        "Creative expression through remixing and adaptation.",
        "Internet subcultures that offer recognition to marginalised interests.",
        "Online challenges that can raise awareness or funds for causes.",
        "Shared references that strengthen community identity.",
    ],
    [
        "Misinformation embedded in content that is easy to believe.",
        "Harmful behaviours promoted by unregulated challenges.",
        "Stereotypes repeated until they appear normal.",
        "Loss of context as content travels between communities.",
        "Unverified content shared as if it were evidence.",
        "Harassment organised through viral pile-ons.",
    ],
    pro_title="Creative and social value of memes",
    con_title="Negative consequences of viral culture",
)

# --------------------------------------------- C. Globalisation
st.write("")
section_header(
    "Globalisation and cultural identity",
    "A wider stage, and pressure towards sameness",
    "Digital networks allow cultural exchange at a scale that was previously "
    "impossible, but they also concentrate attention on a small number of "
    "global producers.",
)

st.markdown(
    "Global communication allows people to encounter music, humour, language "
    "and perspectives from other societies without travelling. Digital "
    "entertainment platforms distribute content internationally, and "
    "user-generated content means that audiences are also producers. For "
    "marginalised voices, this can provide access to audiences that local media "
    "never offered, and cultural diversity can become visible rather than "
    "assumed (Gazi et al., 2024)."
)
st.markdown(
    "The same flows create risks. Platforms tend to reward content that "
    "travels easily, which can favour a narrow set of languages, aesthetics and "
    "formats. Cultural appropriation occurs when elements of a marginalised "
    "culture are taken, stripped of context and profited from by outsiders, and "
    "viral circulation accelerates that process. Local traditions can be "
    "reduced to decorative content consumed outside the community that created "
    "them (Gazi et al., 2024; Tabatabaei et al., 2025)."
)
cards(
    [
        {"icon": "🌐", "title": "Global communication",
         "text": "Everyday contact across national and linguistic borders."},
        {"icon": "🎧", "title": "Digital entertainment",
         "text": "Music, film and video circulate internationally and shape "
                 "taste."},
        {"icon": "🫱", "title": "Marginalised voices",
         "text": "Communities can reach audiences without traditional media "
                 "gatekeepers."},
        {"icon": "🧵", "title": "Cultural diversity",
         "text": "Visibility of many traditions expands cultural awareness."},
        {"icon": "🚫", "title": "Cultural appropriation",
         "text": "Context is stripped when cultural elements are copied for "
                 "profit."},
        {"icon": "🏺", "title": "Local traditions",
         "text": "Preservation requires active documentation, not only online "
                 "circulation."},
    ],
    columns=3,
)

# ------------------------------------------------ D. Future of digital media
st.write("")
section_header(
    "Future of digital media",
    "Where the research points next",
    "The points below are contextual discussion based on the broader themes of "
    "the research. They are not additional research findings.",
)

future_left, future_right = st.columns(2, gap="large")
with future_left:
    st.markdown(
        "Digital communication is likely to become more embedded in everyday "
        "institutions rather than less. As services, education and work continue "
        "to move online, the consequences of unequal access will be felt in more "
        "areas of life, and digital inclusion will increasingly be a condition "
        "of social inclusion (Madi et al., 2026)."
    )
    st.markdown(
        "Algorithmic recommendation will remain central to how cultural content "
        "is encountered. The research suggests that transparency about ranking "
        "and stronger digital literacy are both necessary, because users cannot "
        "manage influences they cannot see (Tabatabaei et al., 2025). Online "
        "communities will continue to offer belonging, but their health will "
        "depend on moderation, norms and the willingness of members to protect "
        "one another."
    )
with future_right:
    cards(
        [
            {"icon": "📡", "title": "Digital communication",
             "text": "Communication becomes more continuous and more embedded "
                     "in institutions."},
            {"icon": "⚙️", "title": "Algorithmic recommendation",
             "text": "Ranking will keep shaping which cultural content is seen "
                     "and valued."},
            {"icon": "👥", "title": "Online communities",
             "text": "Belonging will depend on moderation, norms and mutual "
                     "care."},
            {"icon": "🧭", "title": "Digital citizenship",
             "text": "Responsible participation becomes a civic skill rather "
                     "than an optional one."},
            {"icon": "🌍", "title": "Digital inclusion",
             "text": "Access, affordability and skills remain unresolved "
                     "challenges."},
            {"icon": "🔐", "title": "Privacy and trust",
             "text": "Participation depends on confidence that personal data is "
                     "protected."},
        ],
        columns=2,
    )

# ------------------------------------------- E. Curated resource library
st.write("")
section_header(
    "Curated resource library",
    "Fifteen sources across ten categories",
    "Use the filters to find resources by theme or keyword. Each card shows the "
    "author, year, category and how the source is used on this website.",
)

chapter_counts = {
    category: len([r for r in RESOURCES if r["category"] == category])
    for category in CATEGORIES
}
st.markdown(
    "".join(
        f'<span class="chip">{category} · {count}</span>'
        for category, count in chapter_counts.items()
    ),
    unsafe_allow_html=True,
)

filter_col, search_col = st.columns([1, 1.6], gap="medium")
with filter_col:
    selected_category = st.selectbox(
        "Filter by category", ["All categories"] + CATEGORIES, key="library_category"
    )
with search_col:
    search_term = st.text_input(
        "Search the library",
        placeholder="Try: digital literacy, identity, 2024",
        key="library_search",
    )

filtered = [
    item
    for item in RESOURCES
    if (selected_category == "All categories" or item["category"] == selected_category)
    and (
        not search_term.strip()
        or search_term.strip().lower()
        in " ".join(
            [
                item["title"],
                item["author"],
                item["year"],
                item["category"],
                item["description"],
                item["used_on"],
            ]
        ).lower()
    )
]

st.caption(f"Showing {len(filtered)} of {len(RESOURCES)} curated resources.")

if filtered:
    st.markdown(
        '<div class="resource-grid">'
        + "".join(resource_card(item) for item in filtered)
        + "</div>",
        unsafe_allow_html=True,
    )
else:
    st.info(
        "No resources match this combination of filters. Try a different "
        "category or a shorter search term."
    )

# --------------------------------------------------------- References
st.write("")
section_header(
    "References",
    "All sources used across the website",
    "The reference list follows the Assignment 2 material. Where title, "
    "journal or page details were not supplied, the entry is flagged for review "
    "rather than completed with invented information.",
)
reference_list(RESOURCES)

st.write("")
footer()
