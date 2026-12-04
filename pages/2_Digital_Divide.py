"""Content page 1: The Digital Divide - Understanding Unequal Access."""
import streamlit as st

from components import (
    cards,
    diagram,
    footer,
    img,
    impact,
    page_hero,
    reference_list,
    section_header,
    setup,
)
from data.resources import RESOURCES
from data.statistics import DATA_NOTE, FIGURE_1

setup("Digital Divide", "🌍")

page_hero(
    "Content page 1 · Part A of the research",
    "The Digital Divide: Understanding Unequal Access",
    "What unequal access to digital technologies means, how socioeconomic and "
    "geographical differences produce it, what it costs in education, "
    "employment and inclusion, and why connectivity alone is not enough.",
)

# ------------------------------------------- A. Understanding the divide
st.write("")
section_header(
    "Understanding the digital divide",
    "Inequality begins before the connection",
    "The digital divide describes the gap between people who can use digital "
    "technologies effectively and people who cannot, for reasons that are "
    "social and economic rather than personal.",
)

st.markdown(
    "The digital divide is usually described as the gap between those who have "
    "access to digital technologies and those who do not, but the research "
    "shows that the idea is broader than connectivity. Access depends on "
    "whether a reliable internet connection is available, whether a suitable "
    "device is owned or shared, whether the monthly cost of data and broadband "
    "can be afforded, and whether a person has the digital literacy needed to "
    "use online services with confidence (Ytre-Arne, 2023; Madi et al., 2026)."
)
st.markdown(
    "Digital inequality is therefore not limited to internet connectivity. A "
    "household may have a connection and still be excluded if the only device "
    "is an ageing phone with limited storage, if the data bundle runs out "
    "before the end of the month, or if the services people need are designed "
    "in ways that assume fast connections and advanced skills (Adejumobi and "
    "Aligwo, 2025)."
)

divide_items = [
    {"icon": "🌐", "title": "Internet access",
     "text": "Whether a reliable, usable connection is available where a "
             "person lives, studies or works."},
    {"icon": "📱", "title": "Device availability",
     "text": "Whether a person owns a suitable device, or has to depend on a "
             "shared or outdated one."},
    {"icon": "💰", "title": "Internet affordability",
     "text": "Whether data, broadband and equipment fit within a household "
             "budget each month."},
    {"icon": "🧠", "title": "Digital literacy",
     "text": "Whether a person has the skills to use platforms, services and "
             "information safely and critically."},
    {"icon": "🛠️", "title": "Ability to use services",
     "text": "Whether online services are usable in practice, including on "
             "mobile devices and for people with different abilities."},
    {"icon": "⚖️", "title": "Digital inequality",
     "text": "The wider pattern of advantage and disadvantage that these "
             "differences produce between social groups."},
]
cards(divide_items, columns=3)

# ---------------------------------------------- B. Socioeconomic disparities
st.write("")
section_header(
    "Socioeconomic disparities",
    "Income shapes what digital participation costs",
    "Digital participation carries continuing costs, and those costs fall "
    "unevenly on households with limited incomes.",
)

income_left, income_right = st.columns([1.1, 0.9], gap="large")
with income_left:
    st.markdown(
        "Income inequality is one of the clearest drivers of digital exclusion. "
        "Smartphones, computers, tablets and accessories are not one-off "
        "purchases in practice, because devices need replacing and repairing, "
        "and broadband or mobile data must be paid for every month. For "
        "low-income households these continuing expenses compete directly with "
        "food, rent, transport and energy, and the digital cost is often the "
        "one that is postponed (Madi et al., 2026)."
    )
    st.markdown(
        "The consequence is a form of exclusion that is easy to overlook. A "
        "student may complete coursework on a phone because the household has "
        "no computer; a job seeker may be unable to upload documents because a "
        "data bundle has expired; a family may share one device between several "
        "people with different needs. Digital skills matter here as well, "
        "because affordability and literacy reinforce one another: households "
        "that cannot afford regular access also have fewer opportunities to "
        "build confidence with digital tools (Greiman et al., 2025)."
    )
with income_right:
    st.markdown(
        img(
            "digital-divide.jpg",
            "Illustration of unequal connectivity between an urban area and a remote region",
        ),
        unsafe_allow_html=True,
    )

st.write("")
cards(
    [
        {"icon": "🏠", "title": "Household income",
         "text": "Limited income makes monthly connectivity and device "
                 "replacement difficult to sustain."},
        {"icon": "📵", "title": "Device cost",
         "text": "The price of smartphones and computers determines whether "
                 "learning and job searching can be done properly."},
        {"icon": "📶", "title": "Broadband subscriptions",
         "text": "Recurring subscription costs push some households towards "
                 "unreliable, temporary or shared connections."},
        {"icon": "🎓", "title": "Digital skills",
         "text": "Affordability and skills reinforce each other, so exclusion "
                 "tends to persist across generations."},
        {"icon": "🏛️", "title": "Access to online services",
         "text": "When public and private services move online, those without "
                 "affordable access lose practical rights and opportunities."},
    ],
    columns=3,
)

# --------------------------------------------- C. Geographical disparities
st.write("")
section_header(
    "Geographical disparities",
    "Where a person lives still shapes what they can reach",
    "Rural and remote communities face barriers that are different from "
    "income barriers, but they produce similar outcomes.",
)

geo_left, geo_right = st.columns(2, gap="large")
with geo_left:
    st.markdown(
        "Geographical location influences digital access through the physical "
        "infrastructure that delivers connectivity. Urban areas generally "
        "attract denser broadband networks and more competing service "
        "providers, while remote and sparsely populated regions are more "
        "expensive to connect and therefore less attractive to commercial "
        "investment (Adejumobi and Aligwo, 2025)."
    )
    st.markdown(
        "Where infrastructure is thin, the problem is not only availability but "
        "reliability. A connection that drops during a video class, an "
        "interview or a work shift is not equivalent to a stable one, and "
        "network quality becomes part of the digital divide. Regional "
        "connectivity therefore affects education, remote work and access to "
        "online services in ways that are specific to place, and it interacts "
        "with income because rural households may also pay more for a weaker "
        "service (Ytre-Arne, 2023)."
    )
with geo_right:
    st.markdown(
        img(
            "globalisation.jpg",
            "Stylised world map with glowing connections between regions",
        ),
        unsafe_allow_html=True,
    )

st.write("")
diagram(
    FIGURE_1["title"],
    FIGURE_1["note"],
    FIGURE_1["tiers"],
    FIGURE_1["caption"],
    FIGURE_1["label"],
    FIGURE_1["legend"],
)
st.markdown(
    f'<p class="note" style="margin-top:.9rem">Source: {FIGURE_1["source"]}. '
    "The original figure could not be accessed while this website was built, so "
    "the diagram above is an original explanatory illustration based on the "
    "research discussion, not a reproduction of published data.</p>",
    unsafe_allow_html=True,
)

# ------------------------------------------------ D. Consequences
st.write("")
section_header(
    "Consequences of unequal digital access",
    "Three areas where exclusion becomes visible",
    "The effects of the digital divide appear in education, employment and "
    "social inclusion. Select a tab to read each section.",
)

tab_education, tab_employment, tab_inclusion = st.tabs(
    ["🎓 Education", "💼 Employment", "🤝 Social inclusion"]
)

with tab_education:
    st.markdown(
        "Online coursework, virtual learning environments and digital learning "
        "resources have become normal parts of education. Students are expected "
        "to watch recorded lectures, submit assignments through portals, "
        "collaborate in shared documents and communicate with lecturers by "
        "email or messaging. Each of these activities assumes a reliable "
        "connection and a suitable device (Kovtoniuk et al., 2022)."
    )
    st.markdown(
        "Where that assumption fails, the effect is not simply inconvenience. "
        "Students who depend on a shared phone may miss synchronous sessions, "
        "struggle to upload large files, or lose work when a connection drops. "
        "Engagement falls, collaboration becomes uneven, and educational "
        "opportunities narrow, even though the student's ability is unchanged "
        "(Greiman et al., 2025)."
    )
    cards(
        [
            {"icon": "💻", "title": "Online coursework",
             "text": "Assignments and portals assume regular, private and "
                     "reliable access."},
            {"icon": "🎥", "title": "Virtual learning",
             "text": "Live classes require stable bandwidth for video and "
                     "participation."},
            {"icon": "📚", "title": "Digital resources",
             "text": "E-books, databases and recorded lectures are only "
                     "usable with adequate devices."},
            {"icon": "📉", "title": "Student engagement",
             "text": "Repeated technical failure reduces participation and "
                     "confidence."},
            {"icon": "🧑‍🤝‍🧑", "title": "Online collaboration",
             "text": "Group work becomes unequal when some members cannot "
                     "join shared spaces."},
            {"icon": "🎯", "title": "Educational opportunity",
             "text": "Access differences translate into different learning "
                     "outcomes and progression."},
        ],
        columns=2,
    )

with tab_employment:
    st.markdown(
        "Employment has moved online in similar ways. Job vacancies are "
        "advertised on recruitment websites, applications are submitted through "
        "portals, interviews are conducted by video, and professional "
        "networking increasingly happens on platforms rather than at events. "
        "Digital training and certification also assume that employees can "
        "study online (Khan et al., 2026)."
    )
    st.markdown(
        "For job seekers with limited access, these changes create practical "
        "barriers: an application form that times out, a profile that cannot be "
        "updated, a video interview conducted on a phone with a weak signal. "
        "Because recruitment is competitive, such barriers can remove a "
        "candidate before their qualifications are ever considered (Greiman et "
        "al., 2025)."
    )
    cards(
        [
            {"icon": "🔎", "title": "Online job searches",
             "text": "Vacancies are concentrated on digital job boards and "
                     "platforms."},
            {"icon": "📄", "title": "Recruitment websites",
             "text": "Applications require accounts, uploads and reliable "
                     "sessions."},
            {"icon": "📞", "title": "E-recruitment",
             "text": "Automated screening and online tests assume consistent "
                     "connectivity."},
            {"icon": "🤝", "title": "Professional networking",
             "text": "Opportunities increasingly circulate through digital "
                     "professional networks."},
            {"icon": "🎓", "title": "Digital training",
             "text": "Workplace learning and certification are delivered "
                     "online."},
            {"icon": "📈", "title": "Employment opportunity",
             "text": "Access gaps affect who can compete for available work."},
        ],
        columns=2,
    )

with tab_inclusion:
    st.markdown(
        "Social inclusion depends on access to information and services. "
        "Government notices, health information, community announcements, "
        "banking and transport services increasingly assume that people can "
        "reach them online. When access is uneven, participation in community "
        "life becomes uneven as well (Ytre-Arne, 2023)."
    )
    st.markdown(
        "Digital exclusion is therefore a social process rather than a private "
        "disadvantage. People who cannot take part online may lose access to "
        "information, to decisions that affect them and to the informal "
        "networks through which communities organise. The risk is cumulative: "
        "each missed service makes later participation harder (Sutrisno, 2023)."
    )
    cards(
        [
            {"icon": "📰", "title": "Access to information",
             "text": "Public information is increasingly published online "
                     "first."},
            {"icon": "🏘️", "title": "Community participation",
             "text": "Local groups coordinate meetings and support through "
                     "digital channels."},
            {"icon": "🏛️", "title": "Online services",
             "text": "Administrative, health and financial services assume "
                     "digital access."},
            {"icon": "🚪", "title": "Social exclusion",
             "text": "Those who cannot participate may be excluded from "
                     "decisions and support."},
            {"icon": "🗳️", "title": "Digital participation",
             "text": "Civic voice and consultation increasingly depend on "
                     "online engagement."},
        ],
        columns=2,
    )

# ------------------------------------------- E. Critical evaluation
st.write("")
section_header(
    "Critical evaluation",
    "Why providing internet access alone cannot eliminate inequality",
    "Connectivity is a necessary condition for digital inclusion, but the "
    "research shows that it is not a sufficient one.",
)

st.markdown(
    "A common assumption is that extending internet coverage will close the "
    "digital divide. The research does not support that conclusion. Madi et al. "
    "(2026) and Ytre-Arne (2023) show that access is experienced through "
    "devices, costs, skills and the design of services, so a connection that is "
    "expensive, unreliable or unusable in practice does not produce equal "
    "participation. If the underlying conditions are unchanged, new "
    "infrastructure can coexist with continuing inequality."
)

impact(
    [
        "Affordable broadband and data so that connectivity is sustainable, "
        "not temporary (Madi et al., 2026).",
        "Rural and regional infrastructure investment so that reliability "
        "matches availability (Adejumobi and Aligwo, 2025).",
        "Digital literacy programmes that build confidence and critical use "
        "(Greiman et al., 2025).",
        "Device affordability, including refurbishment and shared-access "
        "schemes.",
        "Accessible service design that works on mobile devices and for users "
        "with different abilities.",
        "Shared responsibility between governments, employers, educators and "
        "platforms (Sutrisno, 2023).",
    ],
    [
        "Coverage without affordability leaves subscriptions out of reach.",
        "Coverage without reliability cannot support study, work or services.",
        "Devices without skills do not produce effective use.",
        "Skills without accessible services still exclude users.",
        "Individual effort cannot compensate for structural inequality.",
        "Projects without training and maintenance lose their benefit over "
        "time.",
    ],
    pro_title="What digital inclusion requires",
    con_title="Why access alone is not enough",
)

st.markdown(
    '<p class="note" style="margin-top:1rem">Data note: ' + DATA_NOTE + "</p>",
    unsafe_allow_html=True,
)

# ------------------------------------------------------------ Multimedia
st.write("")
section_header(
    "Watch",
    "An introduction to the digital divide",
    "This short explainer from Mozilla describes what the digital divide is and "
    "why it matters. It is used as supporting context for visitors, not as a "
    "source for the research findings.",
)
st.markdown(
    '<div class="video-frame"><iframe '
    'src="https://www.youtube-nocookie.com/embed/Y2hEiMOgc1g" '
    'title="What is The Digital Divide? Mozilla Explains" '
    'allow="accelerometer; clipboard-write; encrypted-media; gyroscope; '
    'picture-in-picture" allowfullscreen></iframe></div>'
    '<p class="video-caption">Video: <em>What is The Digital Divide? Mozilla '
    'Explains</em> (Mozilla, 2021). Source: '
    '<a href="https://www.youtube.com/watch?v=Y2hEiMOgc1g" target="_blank" '
    'rel="noopener noreferrer">Mozilla on YouTube</a>.</p>',
    unsafe_allow_html=True,
)

# --------------------------------------------------------- References
st.write("")
section_header(
    "References",
    "Sources cited on this page",
    "The references below come from the Assignment 2 research. Bibliographic "
    "details that were not supplied are flagged rather than invented.",
)
reference_list(
    [r for r in RESOURCES if r["used_on"].startswith("Digital Divide")]
)

st.write("")
footer()
