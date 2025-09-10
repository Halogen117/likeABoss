import dash
from dash import html
import dash_bootstrap_components as dbc
from augen.common.constants import Constants


class CommonLayouts:
    def __init__(self):
        pass

    @staticmethod
    def common_button(
        id: str = None, icon: str = "fa-paper-plane", color: str = "primary"
    ):
        return dbc.Button(
            html.I(className=f"fas {icon}"),
            id=id,
            color=color,
            className="ms-2",
            style={
                "borderRadius": "50%",
                "width": "40px",
                "height": "40px",
                "padding": "0",
                "display": "flex",
                "alignItems": "center",
                "justifyContent": "center",
            },
            loading_state={
                "is_loading": True,
                "component_name": id,
            },
        )

    @staticmethod
    def column_card(
        title: str, description: str, icon: str, button_text: str, button_href: str
    ):
        return dbc.Card(
            [
                html.Div(
                    [
                        html.I(
                            className=f"fas {icon} fa-2x",
                            style={"color": Constants.COLOURS["primary"]},
                        ),
                        html.H3(
                            title,
                            className="h5 mt-3 mb-2",
                            style={"color": Constants.COLOURS["primary"]},
                        ),
                        CommonLayouts.small_box_caption(description),
                        dbc.Button(
                            button_text,
                            href=button_href,
                            color="link",
                            size="sm",
                            className="p-0",
                            style={"color": Constants.COLOURS["primary"]},
                        ),
                    ],
                    className="text-center p-3",
                )
            ],
            className="border-0 shadow-sm h-100",
            style={"border-radius": "12px"},
        )

    @staticmethod
    def small_box_caption(caption: str):
        return html.P(
            caption,
            className="text-muted small mb-2",
        )

    @staticmethod
    def big_title(text):
        return html.H1(
            text,
            style={
                "fontSize": "2.5rem",
                "fontWeight": "600",
                "color": Constants.COLOURS["primary"],
                "marginTop": "0.5rem",
                "marginBottom": "0.5rem",
            },
        )

    @staticmethod
    def mid_title(text):
        """Mid-sized title for section pages"""
        return html.H2(
            text,
            style={
                "fontSize": "1.8rem",
                "fontWeight": "500",
                "color": Constants.COLOURS["primary"],
                "marginBottom": "0.3rem",
            },
        )

    @staticmethod
    def small_title(text):
        """Small title for subsections"""
        return html.H3(
            text,
            style={
                "fontSize": "1.4rem",
                "fontWeight": "500",
                "color": Constants.COLOURS["primary"],
                "marginBottom": "0.2rem",
            },
        )

    @staticmethod
    def big_caption(caption: str):
        return html.P(
            caption,
            className="lead text-center mb-4",
            style={"color": "#495057", "font-size": "1.4rem"},
        )

    @staticmethod
    def medium_caption(text):
        return html.P(
            text,
            style={
                "fontSize": "1rem",
                "color": "#6c757d",
                "marginBottom": "1.5rem",
            },
        )

    @staticmethod
    def comming_soon(title: str, description: str):
        return html.Div(
            [
                html.H1(title, className="text-center mb-4"),
                html.P(f"{description} - Coming soon", className="text-center"),
            ],
            className="container py-4",
        )

    @staticmethod
    def nav_item(title: str, href: str, icon: str = None):
        return dbc.NavItem(
            dbc.NavLink(
                [
                    html.I(
                        className=f"fas {icon if icon else 'fa-circle'} me-1",
                        style={"font-size": "0.9rem"},
                    ),
                    title,
                ],
                href=href,
                style={
                    "font-weight": "500",
                    "padding": "0.25rem 0.6rem",
                    "font-size": "0.9rem",
                    "color": Constants.COLOURS["text_light"],
                },
            )
        )

    @staticmethod
    def nav_bar_brand(title: str, href: str, icon: str = None):
        return dbc.NavbarBrand(
            [
                html.I(
                    className=f"fas {icon if icon else 'fa-graduation-cap'} me-2",
                    style={
                        "color": Constants.COLOURS["text_light"],
                        "font-size": "1.1rem",
                    },
                ),
                title,
            ],
            href=href,
            style={
                "font-size": "1.1rem",
                "font-weight": "500",
                "color": Constants.COLOURS["text_light"],
                "margin-right": "1rem",
            },
        )

    @staticmethod
    def explore_module(title: str, main_tag: str, sub_tag: str, description: str):
        return {
            "title": title,
            "tags": [
                {"text": main_tag, "color": "primary"},
                {"text": sub_tag, "color": "secondary"},
            ],
            "description": description,
        }

    @staticmethod
    def scenario_prompt(prompt: str = None):
        if prompt:
            return html.P(prompt, className="mb-3")
        else:
            return html.P(
                "What are your impressions of this scene? How would you react in this conversation?",
                className="mb-3",
            )

    @staticmethod
    def page_container(title: str, subtitle: str = None, children=None):
        """Standard page container with consistent styling from communications page"""
        return html.Div(
            [
                # Breadcrumb and title container
                dbc.Container(
                    [
                        dbc.Breadcrumb(
                            items=[
                                {"label": subtitle, "href": "/"} if subtitle else None,
                                {"label": title, "active": True},
                            ],
                            className="pt-3",
                        ),
                        html.H2(title, className="mb-4"),
                    ],
                    fluid=True,
                ),
                # Main content
                dbc.Container(
                    children if children else [],
                    className="py-3",
                    fluid=True,
                ),
            ],
            style={
                "background": Constants.DEFAULT_BG["background"],
                "minHeight": "100vh",
            },
        )

    @staticmethod
    def content_card(children, extra_classes="", card_id=""):
        return dbc.Card(
            children,
            className=f"border-0 shadow-sm {extra_classes}",
            style={"background": Constants.DEFAULT_BG["background"]},
            id=card_id,
        )
