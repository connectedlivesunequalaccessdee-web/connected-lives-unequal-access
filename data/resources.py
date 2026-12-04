"""Curated resource library for the Connected Lives website.

Each entry comes from the Assignment 2 reference list supplied with the brief.
Article titles, journal names, page numbers and article URLs were not part of the
supplied material, so those fields are deliberately flagged for review instead of
being invented. Each entry links to a Google Scholar search for the cited author and
year so visitors can locate the source themselves.
"""
from __future__ import annotations

from urllib.parse import quote_plus

CATEGORIES = [
    "Digital Inequality",
    "Internet Access",
    "Digital Literacy",
    "Social Networking",
    "Online Communities",
    "Cultural Change",
    "Viral Trends",
    "Globalisation",
    "Digital Identity",
    "Digital Citizenship",
]

#: Fields needed for a complete reference, with the labels shown when missing.
CITATION_FIELDS = (
    ("article_title", "article title"),
    ("journal", "journal"),
    ("volume", "volume"),
    ("issue", "issue"),
    ("pages", "pages"),
    ("doi", "DOI"),
)


def _scholar(author: str, year: str) -> str:
    return "https://scholar.google.com/scholar?q=" + quote_plus(f"{author} {year}")


def _finalise(record: dict) -> dict:
    """Resolve the outbound link and flag any bibliographic field still missing."""
    if record.get("doi"):
        record["doi_url"] = "https://doi.org/" + record["doi"]
        record["url"] = record["doi_url"]
        record["link_label"] = "Open the published article (DOI)"
    elif record.get("publisher_url"):
        record["url"] = record["publisher_url"]
        record["link_label"] = "Visit the publisher website"
    else:
        record["url"] = _scholar(record["author"], record["year"])
        record["link_label"] = "Search this reference on Google Scholar"
    record["missing"] = [
        label for key, label in CITATION_FIELDS if not record.get(key)
    ]
    record["pending"] = (
        "Needs review: " + ", ".join(record["missing"]) + "."
        if record["missing"]
        else ""
    )
    return record


def _entry(author, year, category, description, publisher, used_on, **details):
    record = {
        "title": author + " (" + year + ")",
        "author": author,
        "year": year,
        "category": category,
        "description": description,
        "publisher": publisher,
        "used_on": used_on,
        "article_title": None,
        "journal": None,
        "volume": None,
        "issue": None,
        "pages": None,
        "doi": None,
        "doi_url": None,
        "publisher_url": None,
    }
    record.update(details)
    return _finalise(record)


RESOURCES = [
    _entry(
        "Ytre-Arne", "2023", "Digital Inequality",
        "Supports the discussion of how digital access and everyday media use "
        "shape participation and inequality in daily life.",
        "Journal details to be confirmed", "Digital Divide page"),
    _entry(
        "Adejumobi and Aligwo", "2025", "Internet Access",
        "Contributes to the explanation of unequal internet access and the "
        "conditions that reproduce digital exclusion.",
        "Journal details to be confirmed", "Digital Divide page"),
    _entry(
        "Darovanets", "2024", "Social Networking",
        "Used in the analysis of social networking practices and their social "
        "consequences for users and communities.",
        "Journal details to be confirmed", "Social Networking page"),
    _entry(
        "Gazi et al.", "2024", "Globalisation",
        "Supports the globalisation discussion on cross-border communication, "
        "cultural exchange and digital media flows.",
        "Journal details to be confirmed", "Blog and Resources page"),
    _entry(
        "Greiman et al.", "2025", "Digital Literacy",
        "Informs the discussion of digital skills and the role of literacy in "
        "education and employment opportunities.",
        "Journal details to be confirmed", "Digital Divide page"),
    _entry(
        "Khan et al.", "2026", "Online Communities",
        "Used to examine online community participation, collaboration and "
        "belonging in digital spaces.",
        "Journal details to be confirmed", "Social Networking page"),
    _entry(
        "Kovtoniuk et al.", "2022", "Online Communities",
        "Supports the explanation of community building and virtual learning "
        "environments in networked settings.",
        "Journal details to be confirmed", "Digital Divide page"),
    _entry(
        "Kravchenko et al.", "2025", "Cultural Change",
        "Contributes to the analysis of changing cultural values, beliefs and "
        "social expectations in digital culture.",
        "Journal details to be confirmed", "Blog and Resources page"),
    _entry(
        "Madi et al.", "2026", "Digital Inequality",
        "Informs the critical evaluation of why connectivity alone does not "
        "remove digital inequality.",
        "Journal details to be confirmed", "Digital Divide page"),
    _entry(
        "Manago and McKenzie", "2022", "Social Networking",
        "Used in the critical discussion of social comparison, identity work "
        "and self-presentation on social platforms.",
        "Journal details to be confirmed", "Social Networking page"),
    _entry(
        "Nugraha et al.", "2023", "Cultural Change",
        "Supports the discussion of digital culture, changing values and "
        "participation in online spaces.",
        "Journal details to be confirmed", "Blog and Resources page"),
    _finalise(
        {
            "title": "Social Media Today (2024)",
            "author": "Social Media Today",
            "year": "2024",
            "category": "Internet Access",
            "description": "Attributed source for Figure 1, Digital Access "
            "Disparities Across Regions, used to explain regional differences "
            "in digital access.",
            "publisher": "Social Media Today",
            "used_on": "Digital Divide page (Figure 1)",
            "publisher_url": "https://www.socialmediatoday.com/",
        }
    ),
    _entry(
        "Stasberger", "2023", "Digital Identity",
        "Informs the exploration of digital identity, self-expression and the "
        "presentation of the self online.",
        "Journal details to be confirmed", "Social Networking page"),
    _entry(
        "Sutrisno", "2023", "Digital Citizenship",
        "Supports the discussion of responsible online participation and "
        "digital citizenship in networked society.",
        "Journal details to be confirmed", "Blog and Resources page"),
    _entry(
        "Tabatabaei et al.", "2025", "Viral Trends",
        "Used to examine viral trends, algorithmic recommendation and the "
        "spread of content through digital platforms.",
        "Journal details to be confirmed", "Blog and Resources page"),
]


def by_category(category: str):
    return [item for item in RESOURCES if item["category"] == category]
