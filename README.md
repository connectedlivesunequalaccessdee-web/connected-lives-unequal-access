# Connected Lives, Unequal Access

**Exploring How Digital Media Shapes Access, Relationships, Communities and Cultural Identity.**

A five-page educational website built with Python and Streamlit for the Lab 2 Website Development assignment. The site presents the Assignment 2 research on the digital divide, social networking and digital culture in a professional, responsive, editorial format.

---

## Project structure

```
connected_lives_unequal_access/
├── app.py                      # Home page (entry point)
├── components.py               # Shared layout, styling helpers, footer
├── style.css                   # Custom CSS design system
├── requirements.txt
├── README.md
├── reflection.md
├── .gitignore
├── .streamlit/
│   └── config.toml             # Streamlit theme configuration
├── pages/
│   ├── 1_About.py              # About the Digital Experience
│   ├── 2_Digital_Divide.py     # The Digital Divide: Understanding Unequal Access
│   ├── 3_Social_Networking.py  # Social Networking and Online Communities
│   └── 4_Blog_Resources.py     # Digital Culture, Viral Trends and Global Connections
├── assets/
│   ├── images/                 # Six local illustrations used across the site
│   ├── icons/
│   └── videos/
└── data/
    ├── resources.py            # Curated resource library (15 sources, 10 categories)
    └── statistics.py           # Figure 1 diagram content and site facts
```

## The five pages

| Page | File | Content |
| --- | --- | --- |
| Home | `app.py` | Hero section, introduction, three research themes, seven key concepts, opportunities and risks, links to all four other pages |
| About | `pages/1_About.py` | Website purpose, aim, seven objectives, research scope, target audience, proposed capstone project social impacts, the eight design principles and seven elements of web design |
| Digital Divide | `pages/2_Digital_Divide.py` | Meaning of the digital divide, socioeconomic and geographical disparities, Figure 1 qualitative explanatory diagram and an embedded explainer video, consequences for education, employment and social inclusion, critical evaluation |
| Social Networking | `pages/3_Social_Networking.py` | Introduction to social networking, Facebook and Instagram case studies, communication and collaboration with LinkedIn, identity and activism, critical evaluation, platform comparison table |
| Blog and Resources | `pages/4_Blog_Resources.py` | Cultural values, memes and viral trends, globalisation, the future of digital media, filterable resource library, full reference list |

## Running the website locally

```bash
# 1. Create and activate a virtual environment
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS / Linux:
source .venv/bin/activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the application
streamlit run app.py
```

The site opens at `http://localhost:8501`. The four additional pages are reached through the navigation bar and are also addressable directly, for example `http://localhost:8501/Digital_Divide`.

## Design system

- **Colours:** deep navy `#14213D`, electric blue `#2563EB`, violet `#7C3AED`, white `#FFFFFF`, light grey `#F5F7FA`, charcoal text `#263238`.
- **Typography:** Poppins for headings and Inter for body text, loaded from Google Fonts with system fallbacks.
- **Components:** custom CSS for the hero, page heroes, cards, stat strip, impact panels, comparison table, figure, resource cards, expanders and footer.
- **Responsive behaviour:** breakpoints at 1024 px, 900 px and 560 px collapse card grids, stack the comparison table, resize headings and reduce padding so that no horizontal scrolling occurs.

## Interactive features

- Consistent five-link navigation at the top and bottom of every page.
- Hero buttons that route directly to the Digital Divide and About pages.
- "Read more" expanders on the homepage and the Facebook case study.
- Tabbed consequences section (Education, Employment, Social inclusion) on the Digital Divide page.
- Comparison table for Facebook and Instagram.
- Resource library with category filter, keyword search, live result count and empty-state message.
- External links to publisher websites and Google Scholar searches for each cited author.

## Academic content and data integrity

- All content is based on the supplied Assignment 2 research and cites the fifteen supplied sources in text.
- **No statistics are invented.** The research did not include the numeric values behind Figure 1, so the Digital Divide page presents a clearly labelled qualitative explanatory diagram, with no measured values, rather than fabricated numbers.
- Reference entries keep the author and year exactly as supplied. Titles, journals, volumes and page numbers that were not supplied are **flagged for review** instead of being guessed.
- The proposed capstone project is described only through its expected social impacts, because the research does not define its name or business identity.

## Multimedia

- Six original illustrations stored locally in `assets/images`, each with alternative text.
- A qualitative explanatory diagram (Figure 1) built in HTML and CSS, showing conditions without numeric values.
- One embedded explainer video, *What is The Digital Divide? Mozilla Explains* (Mozilla, 2021), used with visible attribution and a direct link.

## Deployment to Streamlit Community Cloud

1. Push this folder to a GitHub repository named `connected-lives-unequal-access`.
2. Sign in to <https://share.streamlit.io/> with GitHub.
3. Choose **New app**, select the repository and the `main` branch.
4. Set the main file path to `app.py`.
5. Select **Deploy**. The build installs `requirements.txt` automatically.

No secrets, API keys or paid services are required; the application is self-contained.

## Acknowledgements

Illustrations were generated for this project and stored locally so that no image link can break. They are explanatory graphics and do not depict real individuals or real platform interfaces.
