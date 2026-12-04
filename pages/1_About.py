"""About the Digital Experience: aim, objectives, scope, audience,
capstone project impacts, and the design principles and elements used."""
import streamlit as st

from components import cards, footer, img, page_hero, section_header, setup

setup("About", "📘")

page_hero(
    "About this website",
    "About the Digital Experience",
    "The purpose, aim, objectives, research scope and audience of this website, "
    "together with the proposed capstone project's expected social impacts and "
    "the design principles and elements applied throughout.",
)

# ---------------------------------------------------- Meet the Creator
st.write("")
section_header(
    "Creator profile",
    "Meet the Creator",
    "Academic background, motivation behind Connected Lives, Unequal Access, "
    "and what visitors can explore across the website.",
)

st.markdown(
    """<style>
.creator-card {
  background: #fff;
  border: 1px solid var(--line);
  border-radius: 22px;
  box-shadow: var(--shadow);
  overflow: hidden;
  margin-bottom: .4rem;
}
.creator-card-bar {
  height: 5px;
  background: linear-gradient(90deg, var(--navy) 0%, var(--blue) 52%, var(--purple) 100%);
}
.creator-layout {
  display: grid;
  grid-template-columns: minmax(260px, 320px) 1fr;
}
.creator-aside {
  background: linear-gradient(165deg, #F7F9FF 0%, #F3EEFE 100%);
  border-right: 1px solid var(--line);
  padding: 1.7rem 1.5rem;
  display: flex;
  flex-direction: column;
  gap: 1.2rem;
  min-width: 0;
}
.creator-id-top {
  display: flex;
  align-items: center;
  gap: .95rem;
  flex-wrap: wrap;
}
.creator-avatar {
  width: 68px;
  height: 68px;
  flex-shrink: 0;
  border-radius: 18px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-family: 'Poppins', sans-serif;
  font-weight: 700;
  font-size: 1.45rem;
  letter-spacing: .04em;
  color: #fff;
  background: linear-gradient(135deg, var(--navy) 0%, var(--blue) 58%, var(--purple) 100%);
  box-shadow: 0 12px 26px rgba(37, 99, 235, .24);
  border: 2px solid rgba(255, 255, 255, .9);
}
.creator-id-meta {
  min-width: 0;
  flex: 1 1 160px;
}
.creator-card .creator-id-meta .chip {
  margin: 0 0 .4rem;
}
.creator-card h3.creator-name {
  margin: 0;
  font-size: 1.24rem;
  color: var(--navy);
  line-height: 1.2;
}
.creator-card p.creator-role {
  margin: .22rem 0 0;
  font-size: .84rem;
  color: var(--muted);
  line-height: 1.45;
}
.creator-details {
  background: rgba(255, 255, 255, .86);
  border: 1px solid #DCE4F8;
  border-radius: 14px;
  padding: .3rem 1rem;
}
.creator-detail-row {
  padding: .68rem 0;
  border-top: 1px solid var(--line);
}
.creator-detail-row:first-child {
  border-top: none;
}
.creator-detail-label {
  display: block;
  font-size: .68rem;
  font-weight: 600;
  letter-spacing: .1em;
  text-transform: uppercase;
  color: var(--blue);
  margin-bottom: .18rem;
}
.creator-detail-value {
  display: block;
  font-size: .92rem;
  font-weight: 600;
  color: var(--navy);
  line-height: 1.45;
  overflow-wrap: anywhere;
}
.creator-tags {
  display: flex;
  flex-wrap: wrap;
  gap: .15rem;
  margin-top: auto;
}
.creator-main {
  padding: 1.7rem 1.85rem;
  min-width: 0;
}
.creator-subkicker {
  display: inline-flex;
  align-items: center;
  gap: .5rem;
  font-size: .72rem;
  font-weight: 600;
  letter-spacing: .14em;
  text-transform: uppercase;
  color: var(--blue);
  margin: 0 0 .45rem;
}
.creator-subkicker::before {
  content: "";
  width: 18px;
  height: 2px;
  background: linear-gradient(90deg, var(--blue), var(--purple));
}
.creator-card h3.creator-heading {
  margin: 0 0 .75rem;
  font-size: 1.2rem;
  color: var(--navy);
}
.creator-card p.creator-bio {
  margin: 0 0 .85rem;
  color: var(--text);
  font-size: .98rem;
  line-height: 1.72;
}
.creator-divider {
  height: 1px;
  background: var(--line);
  margin: 1.2rem 0 1.15rem;
}
.creator-explore-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: .85rem;
  margin-top: .55rem;
}
.creator-topic {
  background: var(--bg-soft);
  border: 1px solid var(--line);
  border-radius: 14px;
  padding: .95rem 1.05rem;
  transition: transform .16s ease, box-shadow .16s ease, border-color .16s ease;
}
.creator-topic:hover {
  transform: translateY(-2px);
  border-color: #C6D5F2;
  box-shadow: 0 10px 24px rgba(20, 33, 61, .07);
}
.creator-topic.wide {
  grid-column: 1 / -1;
  background: linear-gradient(160deg, #F7F9FF, #F3EEFE);
  border-color: #DCE4F8;
}
.creator-topic-head {
  display: flex;
  align-items: center;
  gap: .55rem;
  margin-bottom: .38rem;
}
.creator-topic-icon {
  width: 30px;
  height: 30px;
  flex-shrink: 0;
  border-radius: 9px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: .95rem;
  background: linear-gradient(135deg, #E8EEFF, #F1EAFE);
}
.creator-card h4.creator-topic-title {
  margin: 0;
  font-size: .93rem;
  color: var(--navy);
  line-height: 1.3;
}
.creator-card p.creator-topic-text {
  margin: 0;
  font-size: .87rem;
  line-height: 1.6;
  color: var(--muted);
}
@media (max-width: 900px) {
  .creator-layout {
    grid-template-columns: 1fr;
  }
  .creator-aside {
    border-right: none;
    border-bottom: 1px solid var(--line);
    padding: 1.4rem 1.25rem;
  }
  .creator-main {
    padding: 1.4rem 1.25rem;
  }
}
@media (max-width: 600px) {
  .creator-explore-grid {
    grid-template-columns: 1fr;
  }
  .creator-card {
    border-radius: 18px;
  }
  .creator-aside,
  .creator-main {
    padding: 1.2rem 1.1rem;
  }
}
</style>
<section class="creator-card" aria-label="Meet the Creator – About Me">
<div class="creator-card-bar"></div>
<div class="creator-layout">
<aside class="creator-aside">
<div class="creator-id-top">
<div class="creator-avatar" aria-hidden="true">DS</div>
<div class="creator-id-meta">
<span class="chip">Creator &amp; Researcher</span>
<h3 class="creator-name">Depinder Singh</h3>
<p class="creator-role">Postgraduate Digital Media Student</p>
</div>
</div>
<div class="creator-details">
<div class="creator-detail-row">
<span class="creator-detail-label">Name</span>
<span class="creator-detail-value">Depinder Singh</span>
</div>
<div class="creator-detail-row">
<span class="creator-detail-label">Student ID</span>
<span class="creator-detail-value">NF3003309</span>
</div>
<div class="creator-detail-row">
<span class="creator-detail-label">Programme</span>
<span class="creator-detail-value">Master of Arts in Digital Media and Global Communication</span>
</div>
</div>
<div class="creator-tags">
<span class="chip">Digital Inequality</span>
<span class="chip">Social Media</span>
<span class="chip">Digital Culture</span>
<span class="chip">Digital Literacy</span>
</div>
</aside>
<div class="creator-main">
<div class="creator-subkicker">Academic background &amp; purpose</div>
<h3 class="creator-heading">Bridging digital media research and everyday life</h3>
<p class="creator-bio">
I am <strong>Depinder Singh</strong> (Student ID: <strong>NF3003309</strong>), a postgraduate student pursuing the <strong>Master of Arts in Digital Media and Global Communication</strong>. My academic studies focus on how digital technologies, networked platforms and global communication flows reshape opportunities, relationships and cultural life across contemporary society.
</p>
<p class="creator-bio">
I developed <strong>Connected Lives, Unequal Access</strong> to translate academic research into a clear, accessible and thoughtfully structured digital experience. Rather than viewing the internet purely as technical infrastructure, this website examines the human, educational and cultural realities behind digital participation—encouraging critical reflection, inclusion and informed engagement online.
</p>
<div class="creator-divider"></div>
<div class="creator-subkicker">What visitors will explore</div>
<div class="creator-explore-grid">
<div class="creator-topic">
<div class="creator-topic-head">
<span class="creator-topic-icon" aria-hidden="true">🌍</span>
<h4 class="creator-topic-title">Digital inequality and unequal access</h4>
</div>
<p class="creator-topic-text">How disparities in internet connectivity, devices, affordability and digital literacy create unequal barriers to education, employment and civic services.</p>
</div>
<div class="creator-topic">
<div class="creator-topic-head">
<span class="creator-topic-icon" aria-hidden="true">💬</span>
<h4 class="creator-topic-title">Social networking: Facebook &amp; Instagram</h4>
</div>
<p class="creator-topic-text">How major social platforms influence everyday interaction, visual self-presentation and public debate alongside risks like misinformation, privacy concerns and comparison.</p>
</div>
<div class="creator-topic">
<div class="creator-topic-head">
<span class="creator-topic-icon" aria-hidden="true">🤝</span>
<h4 class="creator-topic-title">Online communities &amp; digital relationships</h4>
</div>
<p class="creator-topic-text">How messaging channels, groups and collaborative tools build belonging and support across distance while reshaping expectations of connection.</p>
</div>
<div class="creator-topic">
<div class="creator-topic-head">
<span class="creator-topic-icon" aria-hidden="true">🎭</span>
<h4 class="creator-topic-title">Cultural identity &amp; societal impact</h4>
</div>
<p class="creator-topic-text">How memes, viral trends, algorithmic feeds and globalisation shape shared values, cultural expression and identity in a connected world.</p>
</div>
<div class="creator-topic wide">
<div class="creator-topic-head">
<span class="creator-topic-icon" aria-hidden="true">🧭</span>
<h4 class="creator-topic-title">Responsible digital participation and digital awareness</h4>
</div>
<p class="creator-topic-text">How critical digital literacy, ethical online habits, privacy protection and inclusive design support safer, fairer and more thoughtful participation for every user.</p>
</div>
</div>
</div>
</div>
</section>""",
    unsafe_allow_html=True,
)

# ------------------------------------------------------------ A. About
st.write("")
section_header(
    "Purpose",
    "Why the social consequences of digital media matter",
    "Understanding digital media is no longer optional, because participation "
    "in education, work and community life increasingly depends on it.",
)

about_left, about_right = st.columns([1.15, 0.85], gap="large")
with about_left:
    st.markdown(
        "Digital media is embedded in ordinary routines: messages between "
        "family members, coursework submitted online, job applications "
        "completed through recruitment portals, and community news shared in "
        "groups. Because these activities are now routine, the differences "
        "between people who can take part easily and people who cannot become "
        "differences in opportunity (Ytre-Arne, 2023; Adejumobi and Aligwo, "
        "2025)."
    )
    st.markdown(
        "The social consequences of this shift deserve careful attention. "
        "Research on digital inequality shows that access involves not only a "
        "connection but also devices, affordability, skills and services that "
        "people can actually use (Madi et al., 2026). Research on social "
        "networking shows that platforms support connection and community "
        "while also carrying risks such as misinformation, privacy problems "
        "and harmful social comparison (Manago and McKenzie, 2022; Darovanets, "
        "2024). Research on digital culture shows that memes, trends and "
        "recommendations carry values and assumptions that spread quickly "
        "across borders (Nugraha et al., 2023; Gazi et al., 2024)."
    )
    st.markdown(
        "This website therefore treats digital media as a social issue rather "
        "than only a technical one. It brings the Assignment 2 research "
        "together in an accessible form so that students, educators and "
        "general readers can understand the evidence and reflect on their own "
        "participation online."
    )
with about_right:
    st.markdown(
        img(
            "digital-divide.jpg",
            "Illustration contrasting a well-connected city with a remote rural area",
        ),
        unsafe_allow_html=True,
    )

# ---------------------------------------------------------------- B. Aim
st.write("")
section_header(
    "Website aim",
    "The aim of Connected Lives, Unequal Access",
)
st.markdown(
    '<div class="card accent"><div class="icon">🎯</div>'
    "<p style=\"font-size:1.06rem;line-height:1.8;color:#263238;margin:0\">"
    "To examine how digital media influences people's everyday lives by "
    "exploring unequal access to digital technologies, the impact of social "
    "networking platforms on communication and community building, and the "
    "transformation of cultural values, identities and social behaviours. The "
    "website highlights the educational, employment and social consequences "
    "of the digital divide, examines the positive and negative effects of "
    "Facebook and Instagram, and explores how memes, viral trends and "
    "globalisation influence digital culture. Through research-based content, "
    "real-world examples and curated resources, it aims to promote digital "
    "inclusion, digital literacy and responsible online participation."
    "</p></div>",
    unsafe_allow_html=True,
)

# -------------------------------------------------------- C. Objectives
st.write("")
section_header(
    "Objectives",
    "Seven objectives of the website",
    "Each objective maps directly onto the research in the assignment and onto "
    "the content of the five pages.",
)

objective_items = [
    {"icon": "01", "title": "Understand unequal access",
     "text": "Explain what unequal access to digital technologies means and "
             "why it matters for everyday participation."},
    {"icon": "02", "title": "Examine barriers",
     "text": "Examine the socioeconomic and geographical barriers that "
             "produce and reproduce digital exclusion."},
    {"icon": "03", "title": "Investigate exclusion",
     "text": "Investigate the effects of digital exclusion on education and "
             "employment opportunities."},
    {"icon": "04", "title": "Explore platforms",
     "text": "Explore social networking platforms and online communities as "
             "sites of communication and identity."},
    {"icon": "05", "title": "Understand identity",
     "text": "Understand how communication, collaboration and digital "
             "identity are shaped by networked media."},
    {"icon": "06", "title": "Examine cultural change",
     "text": "Examine cultural change, memes, viral trends and globalisation "
             "as parts of digital culture."},
    {"icon": "07", "title": "Encourage participation",
     "text": "Encourage digital literacy, digital inclusion and responsible "
             "online participation among visitors."},
]
cards(objective_items, columns=2)

# ------------------------------------------------------ D. Research scope
st.write("")
section_header(
    "Research scope",
    "Three primary research areas",
    "The scope of the website follows the three research areas of the "
    "assignment. Each area has its own page, and each is connected to the "
    "others: access shapes who can participate, platforms shape how people "
    "communicate, and culture shapes what participation means.",
)

scope_items = [
    {"icon": "🌍", "title": "Digital divide and access issues",
     "text": "Unequal connectivity, devices, affordability and skills, and "
             "their consequences for education, employment and inclusion.",
     "tag": "Page: Digital Divide"},
    {"icon": "💬", "title": "Social networking and online communities",
     "text": "How platforms such as Facebook and Instagram shape "
             "communication, relationships, community building and identity.",
     "tag": "Page: Social Networking"},
    {"icon": "🎭", "title": "Cultural and social norms",
     "text": "Changing values, memes, viral trends, online subcultures and "
             "globalisation as expressions of digital culture.",
     "tag": "Page: Blog and Resources"},
]
cards(scope_items, columns=3)

# ------------------------------------------------------- E. Target audience
st.write("")
section_header(
    "Target audience",
    "Who this website is written for",
    "The content is written in clear academic English for readers who are "
    "studying digital media, teaching about it, or reflecting on their own "
    "digital lives.",
)

audience_items = [
    {"icon": "🎓", "title": "Students",
     "text": "Students researching digital media, communication or the social "
             "effects of technology for coursework."},
    {"icon": "🧑‍🏫", "title": "Educators",
     "text": "Lecturers and teachers who need an accessible summary of the "
             "research for classroom discussion."},
    {"icon": "🔍", "title": "Researchers",
     "text": "Readers who want a clear overview of the three research areas "
             "and pointers to the underlying sources."},
    {"icon": "📱", "title": "Social media users",
     "text": "People who want to understand how the platforms they use every "
             "day shape their relationships and identity."},
    {"icon": "💻", "title": "Digital technology users",
     "text": "Readers interested in how access to devices and connectivity "
             "shapes participation."},
    {"icon": "🌐", "title": "Digital society readers",
     "text": "Anyone interested in inclusion, digital literacy and the "
             "cultural consequences of digital media."},
]
cards(audience_items, columns=3)

# ------------------------------------------------- F. Capstone project
st.write("")
section_header(
    "Proposed capstone project: social impact",
    "Expected social impacts of the proposed project",
    "The research proposes a capstone project and considers the social impact "
    "it is expected to have. The project is described here only through its "
    "expected impacts, because the assignment research does not define its "
    "name or business identity.",
)

st.markdown(
    "The proposed capstone project is discussed in the research in terms of "
    "the social outcomes it is expected to support. The impacts below are "
    "presented as expectations from the research, not as evidence from a "
    "completed evaluation (Sutrisno, 2023; Greiman et al., 2025)."
)

impact_items = [
    {"icon": "🤝", "title": "Expected social inclusion",
     "text": "Wider participation in online services, learning and community "
             "activity for groups that are currently excluded."},
    {"icon": "♿", "title": "Accessibility and affordability",
     "text": "Attention to whether services are affordable and usable by "
             "people with different devices, abilities and incomes."},
    {"icon": "💬", "title": "Interactive communication",
     "text": "Opportunities for two-way communication between users and "
             "services rather than one-way information delivery."},
    {"icon": "📤", "title": "Information sharing",
     "text": "Clearer and fairer sharing of information that people need for "
             "education, employment and everyday decisions."},
    {"icon": "🙋", "title": "User participation",
     "text": "Involvement of users in shaping the service and giving "
             "feedback about what works for them."},
    {"icon": "🔒", "title": "Privacy and security",
     "text": "Protection of personal information and trust as preconditions "
             "for participation."},
    {"icon": "🧠", "title": "Digital literacy",
     "text": "Support for users in developing the skills needed to use "
             "digital services critically and confidently."},
    {"icon": "🛠️", "title": "Training and maintenance",
     "text": "Recognition that a project requires ongoing training and "
             "maintenance, not only an initial launch."},
    {"icon": "📱", "title": "Usability and mobile compatibility",
     "text": "Design that works on the mobile devices most users actually "
             "own, including low-cost handsets."},
    {"icon": "📝", "title": "User feedback and pilot testing",
     "text": "Testing with real users before wider release so that problems "
             "are found and corrected early."},
]
cards(impact_items, columns=2)

# ------------------------------------------------- G. Eight principles
st.write("")
section_header(
    "Eight website design principles",
    "How the eight principles are applied on this site",
    "Each principle is implemented in the design and demonstrated with a "
    "specific example from the pages you are viewing.",
)

principle_items = [
    {"icon": "1", "title": "Simplicity",
     "text": "Each page has one purpose and one clear message. The homepage "
             "introduces the site, the About page explains it, and each "
             "content page covers one research area. Long research text is "
             "broken into short sections and expandable panels."},
    {"icon": "2", "title": "Visual hierarchy",
     "text": "Every page opens with a large page title, followed by smaller "
             "section headings, body text and captions. The hero heading on the "
             "homepage is the largest element on the site, so visitors know "
             "where to start reading."},
    {"icon": "3", "title": "Consistency",
     "text": "The same navy, electric blue and violet palette, the same "
             "Poppins and Inter typefaces, and the same card and button styles "
             "appear on all five pages. Navigation stays in the same position "
             "everywhere."},
    {"icon": "4", "title": "Balance",
     "text": "Text and imagery are distributed evenly. The homepage pairs the "
             "full-width hero image with text, the Digital Divide page places "
             "an illustration beside its explanation, and dense sections are "
             "separated by white space."},
    {"icon": "5", "title": "Contrast",
     "text": "Dark charcoal text sits on white or light grey backgrounds, and "
             "white text sits on the deep navy hero and footer panels. "
             "Headings use a darker navy than body text so they remain "
             "readable for visitors with low vision."},
    {"icon": "6", "title": "Alignment",
     "text": "All content is held inside one centred column of about 1180 "
             "pixels. Cards, images and headings share the same left edge, and "
             "the three-card and four-card grids line up across rows."},
    {"icon": "7", "title": "Proximity",
     "text": "Related content is grouped. Each research theme keeps its heading, "
             "summary and 'Read more' panel together, and each resource card "
             "keeps its category, description and link in one block."},
    {"icon": "8", "title": "Navigation and usability",
     "text": "The same five links appear at the top and bottom of every page, "
             "with descriptive labels and icons. Buttons change pages directly, "
             "filters show live results, and layout stacks on small screens."},
]
cards(principle_items, columns=2)

# ----------------------------------------------- H. Seven web design elements
st.write("")
section_header(
    "Seven elements of web design",
    "How each element is implemented",
    "The seven elements are applied consistently and can be checked in the "
    "pages themselves.",
)

element_items = [
    {"icon": "🧱", "title": "1. Layout",
     "text": "A centred editorial column with full-width hero panels, "
             "responsive multi-column card grids, and generous section spacing. "
             "Columns collapse into a single column on smaller screens."},
    {"icon": "🎨", "title": "2. Colour",
     "text": "Deep navy provides structure and trust, electric blue marks "
             "links and actions, and violet adds accent. White and light grey "
             "keep long research text comfortable to read."},
    {"icon": "🔤", "title": "3. Typography",
     "text": "Poppins is used for headings and Inter for body text, with "
             "generous line height for academic reading. Type sizes scale with "
             "the viewport so headings stay proportionate on mobile."},
    {"icon": "🖼️", "title": "4. Images and graphics",
     "text": "Each page includes a relevant illustration with alternative "
             "text, plus an explanatory diagram on the Digital Divide page. "
             "Images are stored locally so no link can break."},
    {"icon": "🧭", "title": "5. Navigation",
     "text": "Five labelled links with icons appear at the top and bottom of "
             "every page, alongside buttons that move visitors directly to the "
             "next relevant page."},
    {"icon": "⬜", "title": "6. White space",
     "text": "Sections are separated by consistent vertical spacing, cards "
             "carry generous internal padding, and long paragraphs are split so "
             "that the research remains readable rather than dense."},
    {"icon": "📚", "title": "7. Content",
     "text": "Content is drawn from the supplied Assignment 2 research, is "
             "written in clear academic English, uses in-text citations, and "
             "presents positive and negative impacts together."},
]
cards(element_items, columns=2)

st.write("")
footer()
