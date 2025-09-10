from dash import html, page_container
import dash_bootstrap_components as dbc
from augen.common.constants import Constants
from augen.common.utils import encode_image


class AppLandingPageLayout:
    @staticmethod
    def get_layout():
        return html.Div(
            [
                # Side Navigation
                html.Div(
                    [
                        # Logo/Brand
                        html.Div(
                            [
                                dbc.DropdownMenu(
                                    [
                                        dbc.DropdownMenuItem(
                                            [
                                                html.I(
                                                    className="fas fa-sign-out-alt me-2"
                                                ),
                                                "Logout",
                                            ],
                                            href="/",
                                            id="logout-button",
                                        ),
                                        dbc.DropdownMenuItem(
                                            [
                                                html.I(className="fas fa-cog me-2"),
                                                "Settings",
                                            ],
                                            href="/settings",
                                        ),
                                    ],
                                    nav=True,
                                    align_end=True,
                                    toggle_style={
                                        "background": "none",
                                        "border": "none",
                                        "padding": 0,
                                    },
                                    label=html.Img(
                                        src=encode_image(Constants.LOGO),
                                        style={"width": "80px", "height": "80px"},
                                        className="mb-3",
                                    ),
                                ),
                                html.H4("Augen", className="text-light mb-4"),
                            ],
                            className="p-4 text-center",
                        ),
                        # Navigation Links
                        dbc.Nav(
                            [
                                dbc.NavLink(
                                    [
                                        html.I(className="fas fa-user me-2"),
                                        "Profile",
                                    ],
                                    href="/profile",
                                    active="exact",
                                    className="text-light mb-3",
                                ),
                                dbc.NavLink(
                                    [
                                        html.I(className="fas fa-book me-2"),
                                        "Education",
                                    ],
                                    href="/",
                                    active="exact",
                                    className="text-light mb-3",
                                ),
                                dbc.NavLink(
                                    [
                                        html.I(className="fas fa-chart-line me-2"),
                                        "Employment",
                                    ],
                                    href="/employment",
                                    active="exact",
                                    className="text-light mb-3",
                                ),
                                dbc.NavLink(
                                    [
                                        html.I(className="fas fa-comments me-2"),
                                        "Forum",
                                    ],
                                    href="/forum",
                                    active="exact",
                                    className="text-light mb-3",
                                ),
                                dbc.NavLink(
                                    [
                                        html.I(className="fas fa-cog me-2"),
                                        "Settings",
                                    ],
                                    href="/settings",
                                    active="exact",
                                    className="text-light",
                                ),
                            ],
                            vertical=True,
                            pills=True,
                            className="p-3",
                            style={"marginTop": "1rem"},
                        ),
                    ],
                    style={
                        "position": "fixed",
                        "top": 0,
                        "left": 0,
                        "bottom": 0,
                        "width": "250px",
                        "background": Constants.COLOURS["primary"],
                        "color": "white",
                        "padding": "1rem 0",
                        "boxShadow": "2px 0 5px rgba(0,0,0,0.1)",
                        "zIndex": 1000,
                    },
                ),
                # Main Content
                html.Div(
                    page_container,
                    style={
                        "marginLeft": "250px",
                        "padding": "0",
                        "minHeight": "100vh",
                    },
                ),
            ]
        )
