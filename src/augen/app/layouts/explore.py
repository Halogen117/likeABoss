from dash import html
import dash_bootstrap_components as dbc
from augen.common.constants import Constants
from augen.common.components import CommonLayouts
from augen.common.utils import encode_image


class ExplorePageLayout:
    # Module data
    MODULES = [
        CommonLayouts.explore_module(
            "Communication Module 1",
            "Communication",
            "Tag 02",
            "Learn and practice communication skills such as recognizing social cues",
        ),
        CommonLayouts.explore_module(
            "Communication Module 2",
            "Communication",
            "Tag 01",
            "Advanced communication techniques and practical exercises",
        ),
        CommonLayouts.explore_module(
            "Self-Advocacy Module 1",
            "Self-Advocacy",
            "Tag 01",
            "Develop skills to effectively communicate your needs and rights",
        ),
        CommonLayouts.explore_module(
            "Time Management Module",
            "Time Management",
            "Tag 03",
            "Learn strategies for better time management and planning",
        ),
        CommonLayouts.explore_module(
            "Workplace Flexibility Module",
            "Workplace Flexibility",
            "Tag 02",
            "Adapt to changing workplace situations and requirements",
        ),
    ]

    # Common styles
    STYLES = {
        "card": {
            "image": {"width": "100%", "height": "auto"},
            "link": {
                "position": "absolute",
                "top": 0,
                "left": 0,
                "right": 0,
                "bottom": 0,
            },
        },
        "search": {"borderRadius": "20px"},
        "container": {"background": "#f8f9fa", "minHeight": "100vh"},
    }

    @staticmethod
    def get_module_card(module):
        return dbc.Card(
            [
                dbc.Row(
                    [
                        # Image column
                        dbc.Col(
                            html.Img(
                                src=encode_image(
                                    Constants.LEARNING_MATERIALS_IMAGES[
                                        "communication"
                                    ]["img_src"]
                                ),
                                style=ExplorePageLayout.STYLES["card"]["image"],
                            ),
                            width=3,
                            className="p-3",
                        ),
                        # Content column
                        dbc.Col(
                            [
                                dbc.Row(
                                    [
                                        # Title and tags
                                        dbc.Col(
                                            [
                                                html.H4(module["title"]),
                                                *[
                                                    dbc.Badge(
                                                        tag["text"],
                                                        color=tag["color"],
                                                        className="me-2",
                                                    )
                                                    for tag in module["tags"]
                                                ],
                                            ],
                                            width=10,
                                        ),
                                        # Bookmark icon
                                        dbc.Col(
                                            html.I(
                                                className="far fa-bookmark fa-lg",
                                                style={"cursor": "pointer"},
                                            ),
                                            width=2,
                                            className="text-end",
                                        ),
                                    ]
                                ),
                                html.P(
                                    module["description"], className="text-muted mt-2"
                                ),
                            ],
                            width=9,
                            className="p-3",
                        ),
                    ],
                    className="g-0",
                ),
                # Clickable link overlay
                dbc.NavLink(
                    "",
                    href="/communication",
                    style=ExplorePageLayout.STYLES["card"]["link"],
                ),
            ],
            className="mb-3 position-relative hover-shadow",
        )

    @staticmethod
    def get_filter_section():
        return html.Div(
            [
                html.H5(
                    [html.I(className="fas fa-filter me-2"), "Filter by"],
                    className="mb-3",
                ),
                dbc.Checkbox(
                    id="bookmarks-filter", label="Bookmarks", className="mb-2"
                ),
                dbc.Checkbox(
                    id="recommended-filter", label="Recommended", className="mb-4"
                ),
                html.H6("Skills", className="mb-2"),
                *[
                    dbc.Checkbox(label=skill, className="mb-2")
                    for skill in ["Communication", "Self-Advocacy", "Time Management"]
                ],
            ]
        )

    @staticmethod
    def get_layout():
        """Generate the complete page layout"""
        return html.Div(
            [
                dbc.Container(
                    [
                        # Header section
                        dbc.Row(
                            [
                                dbc.Col(
                                    [
                                        dbc.Breadcrumb(
                                            items=[
                                                {
                                                    "label": "Learning Materials",
                                                    "href": "/",
                                                },
                                                {"label": "Explore", "active": True},
                                            ],
                                            className="pt-3",
                                        ),
                                        html.H2("Explore", className="mb-4"),
                                        dbc.Input(
                                            type="search",
                                            placeholder="Search",
                                            className="mb-4",
                                            style=ExplorePageLayout.STYLES["search"],
                                        ),
                                    ],
                                    width=12,
                                ),
                            ]
                        ),
                        # Main content
                        dbc.Row(
                            [
                                # Filters sidebar
                                dbc.Col(
                                    ExplorePageLayout.get_filter_section(), width=3
                                ),
                                # Module cards
                                dbc.Col(
                                    [
                                        *[
                                            ExplorePageLayout.get_module_card(module)
                                            for module in ExplorePageLayout.MODULES
                                        ]
                                    ],
                                    width=9,
                                ),
                            ]
                        ),
                    ],
                    fluid=True,
                ),
            ],
            style=ExplorePageLayout.STYLES["container"],
        )
