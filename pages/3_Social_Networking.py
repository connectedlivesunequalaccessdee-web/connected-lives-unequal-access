"""Content page 2: Social Networking and Online Communities.

Real-world case-study page using Facebook and Instagram, with LinkedIn as an
additional professional networking example.
"""
import streamlit as st

from components import (
    cards,
    compare_table,
    footer,
    img,
    impact,
    page_hero,
    reference_list,
    section_header,
    setup,
)
from data.resources import RESOURCES

setup("Social Networking", "💬")

page_hero(
    "Content page 2 · Real-world case study",
    "Social Networking and Online Communities",
    "How Facebook and Instagram influence modern society: communication, "
    "community, identity, activism, and the risks that accompany them.",
)

# -------------------------------------------- A. Social networking
st.write("")
section_header(
    "Introduction to social networking",
    "From broadcast media to networked conversation",
    "Social networking sites are platforms where users create profiles, share "
    "content and interact with networks of other users.",
)

intro_left, intro_right = st.columns([1.05, 0.95], gap="large")
with intro_left:
    st.markdown(
        "Social networking sites allow people to create a personal profile, "
        "connect with others, publish text, images and video, and respond to "
        "what other people publish. In practice they combine several functions "
        "that were previously separate: messaging, news distribution, photo "
        "albums, community noticeboards and public commentary (Darovanets, "
        "2024)."
    )
    st.markdown(
        "This combination changes the character of social interaction. "
        "Communication becomes continuous, visible to an audience and recorded, "
        "which means that relationships are maintained in public as well as in "
        "private. Information sharing accelerates, but so does the spread of "
        "unverified content. Online relationships and community engagement can "
        "be deeply supportive, yet they also create new expectations about "
        "availability and self-presentation (Manago and McKenzie, 2022)."
    )
with intro_right:
    st.markdown(
        img(
            "social-networking.jpg",
            "Hands holding smartphones with connected message and reaction icons",
        ),
        unsafe_allow_html=True,
    )

# ------------------------------------------------------- B. Facebook
st.write("")
section_header(
    "Case study 1: Facebook",
    "Connection at scale, and the risks of scale",
    "Facebook is treated in the research as the main example of a general "
    "social networking platform that supports networks, groups and public "
    "conversation.",
)

facebook_left, facebook_right = st.columns([1.05, 0.95], gap="large")
with facebook_left:
    st.markdown(
        "Facebook allows users to maintain a profile, add friends, send "
        "messages, join groups and share content with a network. Its most "
        "distinctive social contribution is the group: a space where families, "
        "neighbourhoods, student cohorts, hobby communities and support networks "
        "can organise around a shared interest. For many users, these groups "
        "provide practical help, local information and a sense of belonging "
        "(Kovtoniuk et al., 2022)."
    )
    st.markdown(
        "The same architecture produces significant risks. Content spreads "
        "quickly and with little context, so misinformation can travel further "
        "than correction. Privacy settings are complex, and personal "
        "information shared within a network can reach audiences the user did "
        "not intend. Algorithmic ranking shapes what people see, which can "
        "reinforce existing beliefs and contribute to polarisation "
        "(Darovanets, 2024; Tabatabaei et al., 2025)."
    )
with facebook_right:
    cards(
        [
            {"icon": "👨‍👩‍👧", "title": "Connecting family and friends",
             "text": "Maintaining relationships across distance through posts "
                     "and messages."},
            {"icon": "💬", "title": "Messaging",
             "text": "Everyday conversation moves into a continuous, recorded "
                     "channel."},
            {"icon": "👥", "title": "Online groups",
             "text": "Shared spaces for neighbourhoods, courses and interests."},
            {"icon": "📰", "title": "Information sharing",
             "text": "News and practical information circulate through "
                     "networks quickly."},
        ],
        columns=2,
    )

impact(
    [
        "Connecting family and friends across long distances.",
        "Messaging that supports everyday coordination and support.",
        "Online groups that build community and organise local activity.",
        "Information sharing that reaches people quickly in emergencies.",
        "Social participation for people with limited mobility.",
        "Collaboration between community organisations and volunteers.",
    ],
    [
        "Misinformation that spreads faster than correction.",
        "Privacy problems caused by complex settings and data collection.",
        "Online abuse, harassment and targeted hostility.",
        "Echo chambers that narrow the range of views encountered.",
        "Confirmation bias reinforced by algorithmic ranking.",
        "Social division when public conversation becomes adversarial.",
    ],
    pro_title="Positive social impacts of Facebook",
    con_title="Negative social impacts of Facebook",
)

with st.expander("Read more: why algorithmic exposure matters"):
    st.markdown(
        "Facebook does not present content in chronological order. Ranking "
        "systems predict which posts are likely to hold attention and show "
        "those first, which means that exposure is shaped by prior behaviour "
        "(Tabatabaei et al., 2025). This is not necessarily harmful, but it "
        "means that two users with different histories can see quite different "
        "versions of the same platform. When ranking rewards emotionally "
        "arousing content, the visibility of misinformation and outrage "
        "increases, and the shared basis for public discussion weakens."
    )

# ------------------------------------------------------ C. Instagram
st.write("")
section_header(
    "Case study 2: Instagram",
    "Visual identity and the pressure of comparison",
    "Instagram is treated in the research as the main example of a "
    "visual-first platform built around images, short video and self-"
    "presentation.",
)

instagram_left, instagram_right = st.columns([0.95, 1.05], gap="large")
with instagram_left:
    cards(
        [
            {"icon": "📸", "title": "Photo sharing",
             "text": "Images become the primary language of communication."},
            {"icon": "🎬", "title": "Reels and stories",
             "text": "Short video and temporary posts encourage frequent "
                     "checking."},
            {"icon": "🎨", "title": "Creative expression",
             "text": "Editing, styling and curation develop visual skills."},
            {"icon": "🌟", "title": "Influencer communication",
             "text": "Creators build direct relationships with audiences."},
        ],
        columns=2,
    )
with instagram_right:
    st.markdown(
        "Instagram centres visual content: photographs, short videos, reels and "
        "stories that disappear after a period of time. This makes the platform "
        "powerful for creative expression and lifestyle inspiration, and it has "
        "produced a culture of influencers who communicate directly with "
        "audiences through curated images (Stasberger, 2023)."
    )
    st.markdown(
        "The visual emphasis also intensifies social comparison. Users are "
        "exposed to edited, selected and often commercially motivated images of "
        "other people's lives, and research links this exposure to body "
        "dissatisfaction, unrealistic lifestyle expectations and consumerism "
        "(Manago and McKenzie, 2022). Because stories are temporary and "
        "constant, the platform encourages frequent checking, which can create "
        "social pressure and concern about privacy."
    )

impact(
    [
        "Photo and video sharing that supports creative practice.",
        "Reels and stories that let people document everyday life.",
        "Creative expression and visual literacy.",
        "Lifestyle inspiration and access to diverse communities.",
        "Digital identity work that allows experimentation.",
        "Direct communication between creators and audiences.",
    ],
    [
        "Social comparison with curated and edited images.",
        "Body dissatisfaction, particularly among young users.",
        "Unrealistic lifestyle expectations shaped by advertising.",
        "Consumerism and sponsored content presented as ordinary life.",
        "Privacy concerns around location and personal images.",
        "Social pressure created by constant, temporary posting.",
    ],
    pro_title="Positive social impacts of Instagram",
    con_title="Negative social impacts of Instagram",
)

# ----------------------------------- D. Communication and collaboration
st.write("")
section_header(
    "Communication and collaboration",
    "Everyday coordination and professional networking",
    "Social platforms now carry much of the communication that used to happen "
    "face to face, by telephone or in person at events.",
)

comm_left, comm_right = st.columns([0.95, 1.05], gap="large")
with comm_left:
    st.markdown(
        img(
            "education-technology.jpg",
            "Students collaborating with laptops and shared digital documents",
        ),
        unsafe_allow_html=True,
    )
with comm_right:
    st.markdown(
        "Long-distance communication has become ordinary: families separated "
        "by migration or study keep in touch through messages and video, and "
        "students coordinate coursework in group chats rather than in "
        "corridors. Online collaboration tools allow several people to edit the "
        "same document, and workplace teams can work across locations and time "
        "zones (Darovanets, 2024)."
    )
    st.markdown(
        "Professional networking shows the same shift in a different register. "
        "LinkedIn is used as a public professional profile, a recruitment "
        "channel and a space for industry discussion. It differs from Facebook "
        "and Instagram in its explicit professional purpose: users present "
        "qualifications and experience rather than everyday social life. Even "
        "so, it shares the same underlying dynamics of visibility, "
        "self-presentation and uneven access, because a professional profile is "
        "only useful to someone who can maintain it online (Khan et al., 2026)."
    )
    cards(
        [
            {"icon": "🌍", "title": "Long-distance communication",
             "text": "Families and friends stay in contact across countries."},
            {"icon": "🧑‍🤝‍🧑", "title": "Online collaboration",
             "text": "Shared documents and group chats support joint work."},
            {"icon": "🎓", "title": "Student communication",
             "text": "Course coordination happens in messaging groups."},
            {"icon": "💼", "title": "Professional networking",
             "text": "LinkedIn connects candidates, employers and colleagues."},
        ],
        columns=2,
    )

# ------------------------------- E. Individual identity and activism
st.write("")
section_header(
    "Individual identity and activism",
    "Self-expression that can travel beyond the individual",
    "Platforms allow people to present an identity, find others with shared "
    "interests and organise around issues they care about.",
)

st.markdown(
    "Digital self-expression is now part of how many people understand "
    "themselves. A profile is a constructed presentation of identity, shaped by "
    "choices about which images to post, which causes to support and which "
    "parts of life to keep private (Stasberger, 2023). For people whose "
    "interests or experiences are not visible in their immediate surroundings, "
    "finding a community online can be genuinely significant: shared interests "
    "provide recognition, language and support."
)
activism_items = [
    {"icon": "🌱", "title": "Environmental campaigns",
     "text": "Campaigns use shared content, hashtags and online petitions to "
             "mobilise support and publicise local issues."},
    {"icon": "⚖️", "title": "Gender equality",
     "text": "Digital networks allow experiences to be shared collectively and "
             "pressures for change to be organised publicly."},
    {"icon": "✊", "title": "Social justice",
     "text": "Activist communities document injustice, coordinate responses and "
             "challenge dominant narratives online."},
    {"icon": "🤝", "title": "Community activism",
     "text": "Neighbourhood groups use platforms to organise support, "
             "volunteering and local campaigns."},
]
cards(activism_items, columns=2)
st.markdown(
    "Online activism is not automatically effective. Visibility can substitute "
    "for action, campaigns can be met with coordinated hostility, and platforms "
    "shape which issues are amplified. Even so, the research treats digital "
    "participation as a real extension of civic life rather than a distraction "
    "from it (Sutrisno, 2023)."
)

# --------------------------------------------- F. Critical evaluation
st.write("")
section_header(
    "Critical evaluation",
    "Opportunities and risks are produced by the same design",
    "The features that make platforms useful also make their risks possible, "
    "which is why responsible use and responsible design both matter.",
)

st.markdown(
    "The evidence does not support a simple judgement that social networking is "
    "either good or harmful. Connection, community and self-expression are real "
    "benefits, and misinformation, comparison and abuse are real harms. What "
    "links them is design: ranking systems that maximise attention, metrics "
    "that make identity measurable, and content moderation that struggles to "
    "keep pace with scale (Tabatabaei et al., 2025; Darovanets, 2024)."
)

impact(
    [
        "Privacy protection through clear settings and minimal data collection.",
        "Content moderation that is consistent, transparent and resourced.",
        "Digital literacy education that includes critical evaluation of "
        "content.",
        "Algorithm transparency so users can understand what shapes their feed.",
        "Responsible platform design that does not optimise only for time "
        "spent.",
        "Meaningful social interaction that is not reduced to metrics "
        "(Manago and McKenzie, 2022).",
    ],
    [
        "Assuming users can manage risks on their own.",
        "Treating moderation as a technical problem only.",
        "Allowing engagement metrics to define social value.",
        "Leaving algorithm design unexamined and unexplained.",
        "Designing for attention at the expense of wellbeing.",
        "Reducing relationships to likes, views and follower counts.",
    ],
    pro_title="What responsible social networking requires",
    con_title="Practices that undermine it",
)

# ------------------------------------------------ G. Comparison
st.write("")
section_header(
    "Comparison",
    "Facebook and Instagram side by side",
    "The two platforms overlap, but their main purposes, features and risks "
    "differ in ways that matter for how people communicate and present "
    "themselves.",
)

compare_table(
    ["Dimension", "Facebook", "Instagram"],
    [
        ("Main purpose",
         "Maintaining a social network and participating in groups and public "
         "conversation.",
         "Sharing visual content and presenting an aesthetic, curated identity."),
        ("Communication features",
         "Messaging, comments, groups, events and long-form posts.",
         "Photos, reels, stories, comments and direct messages."),
        ("Community features",
         "Strong group and page structure for neighbourhoods, courses and "
         "interests.",
         "Communities form around creators, aesthetics and shared visual "
         "interests."),
        ("Identity expression",
         "A broad social profile that mixes family, work and community life.",
         "A visual identity shaped through images, styling and short video."),
        ("Positive social impacts",
         "Connection across distance, practical group support and rapid "
         "information sharing.",
         "Creative expression, inspiration and direct creator communication."),
        ("Potential social risks",
         "Misinformation, privacy problems, abuse, echo chambers and "
         "polarisation.",
         "Social comparison, body dissatisfaction, consumerism and pressure to "
         "post."),
    ],
)

st.markdown(
    '<p class="note" style="margin-top:1rem">No platform statistics are '
    "presented on this page. The comparison is qualitative and follows the "
    "Assignment 2 research rather than platform-reported figures.</p>",
    unsafe_allow_html=True,
)

# --------------------------------------------------------- References
st.write("")
section_header(
    "References",
    "Sources cited on this page",
    "References from the Assignment 2 research. Missing bibliographic details "
    "are flagged rather than invented.",
)
reference_list(
    [r for r in RESOURCES if r["used_on"].startswith("Social Networking")]
)

st.write("")
footer()
