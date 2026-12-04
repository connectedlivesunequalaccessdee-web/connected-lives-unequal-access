"""Contextual notes for the qualitative Figure 1 diagram.

The supplied Assignment 2 research did not include the numeric values behind
Figure 1, so this module deliberately contains no estimated, invented or guessed
figures. It stores only the site's own factual counts and the qualitative
structure of the figure, which the Digital Divide page presents as a clearly
labelled explanatory diagram rather than as measured statistics.
"""
from __future__ import annotations

#: Factual counts about this website itself (not research statistics).
SITE_FACTS = [
    ("5", "main pages"),
    ("3", "research themes"),
    ("15", "curated sources"),
    ("7", "key concepts"),
]

#: Qualitative structure of Figure 1, used for an explanatory diagram only.
FIGURE_1 = {
    "title": "Figure 1: Digital access disparities across regions",
    "source": "Social Media Today (2024)",
    "label": "Illustrative diagram · qualitative, not measured data",
    "note": (
        "The four panels summarise how the research describes access conditions "
        "in different settings. They show relative conditions only: no measured "
        "values, no percentages and no shared numeric scale."
    ),
    "legend": ("More reliable access", "Less reliable access"),
    "tiers": [
        {
            "group": "Urban centres",
            "access": "Generally reliable access",
            "conditions": (
                "Dense networks, competing providers and a wider choice of devices."
            ),
            "participation": "Everyday use with few technical limits.",
        },
        {
            "group": "Regional towns",
            "access": "Broadly available access",
            "conditions": (
                "Coverage is common, but there are fewer providers and speeds "
                "fall at peak times."
            ),
            "participation": "Regular use, interrupted when demand is high.",
        },
        {
            "group": "Low-income households",
            "access": "Access constrained by cost",
            "conditions": (
                "Data budgets and shared or ageing devices limit how much can "
                "be done online."
            ),
            "participation": "Use is planned around cost rather than need.",
        },
        {
            "group": "Remote and rural areas",
            "access": "Limited access",
            "conditions": (
                "Thin infrastructure and higher prices for a weaker service."
            ),
            "participation": "Participation is intermittent and easily lost.",
        },
    ],
    "caption": (
        "Qualitative pattern drawn from the discussion of digital access "
        "disparities attributed to Social Media Today (2024). No values are "
        "shown because the original figure could not be verified; insert the "
        "published figure, with its own data, if it becomes available."
    ),
}

#: Reminder shown wherever a data claim would otherwise be needed.
DATA_NOTE = (
    "No statistics are presented on this page unless they come from the "
    "supplied research. Patterns are described qualitatively."
)
