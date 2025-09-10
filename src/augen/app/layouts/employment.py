from dash import html
import dash_bootstrap_components as dbc
from augen.common.constants import Constants
from augen.common.components import CommonLayouts
from augen.common.utils import encode_image


class EmploymentPageLayout:
    @staticmethod
    def get_layout():
        return html.Div(
            [
                dbc.Container(
                    [
                        dbc.Row(
                            dbc.Col(
                                CommonLayouts.big_title("Employment Tools"),
                                width={"size": 10, "offset": 1},
                                className="mb-4",
                            )
                        ),
                        dbc.Row(
                            [
                                # Resume Builder Card
                                dbc.Col(
                                    dbc.NavLink(
                                        dbc.Card(
                                            [
                                                dbc.CardImg(
                                                    src=encode_image(
                                                        Constants.EMPLOYMENT_TOOLS[
                                                            "resume"
                                                        ]["img_src"]
                                                    ),
                                                    top=True,
                                                    style={
                                                        "padding": "5px",
                                                        "max-height": "180px",
                                                        "object-fit": "contain",
                                                        "width": "auto",
                                                    },
                                                ),
                                                dbc.CardBody(
                                                    html.H4(
                                                        "Resume Builder",
                                                        className="text-center",
                                                        style={"fontSize": "1.5rem"},
                                                    ),
                                                    className="p-2",
                                                ),
                                            ],
                                            className="h-100 shadow-sm",
                                            style={
                                                "border-radius": "10px",
                                                "max-width": "300px",
                                            },
                                        ),
                                        href="/resume-builder",
                                        style={"textDecoration": "none"},
                                    ),
                                    xs=12,
                                    sm=6,
                                    md=4,
                                    className="mb-4",
                                ),
                                # Mock Interview Card
                                dbc.Col(
                                    dbc.NavLink(
                                        dbc.Card(
                                            [
                                                dbc.CardImg(
                                                    src=encode_image(
                                                        Constants.EMPLOYMENT_TOOLS[
                                                            "interview"
                                                        ]["img_src"]
                                                    ),
                                                    top=True,
                                                    style={
                                                        "padding": "5px",
                                                        "max-height": "180px",
                                                        "object-fit": "contain",
                                                        "width": "auto",
                                                    },
                                                ),
                                                dbc.CardBody(
                                                    html.H4(
                                                        "Mock Interview Simulator",
                                                        className="text-center",
                                                        style={"fontSize": "1.5rem"},
                                                    ),
                                                    className="p-2",
                                                ),
                                            ],
                                            className="h-100 shadow-sm",
                                            style={
                                                "border-radius": "10px",
                                                "max-width": "300px",
                                            },
                                        ),
                                        href="/mock-interview",
                                        style={"textDecoration": "none"},
                                    ),
                                    xs=12,
                                    sm=6,
                                    md=4,
                                    className="mb-4",
                                ),
                                # Skill Certifications Card
                                dbc.Col(
                                    dbc.NavLink(
                                        dbc.Card(
                                            [
                                                dbc.CardImg(
                                                    src=encode_image(
                                                        Constants.EMPLOYMENT_TOOLS[
                                                            "skills"
                                                        ]["img_src"]
                                                    ),
                                                    top=True,
                                                    style={
                                                        "padding": "5px",
                                                        "max-height": "180px",
                                                        "object-fit": "contain",
                                                        "width": "auto",
                                                    },
                                                ),
                                                dbc.CardBody(
                                                    html.H4(
                                                        "Skill Certifications",
                                                        className="text-center",
                                                        style={"fontSize": "1.5rem"},
                                                    ),
                                                    className="p-2",
                                                ),
                                            ],
                                            className="h-100 shadow-sm",
                                            style={
                                                "border-radius": "10px",
                                                "max-width": "300px",
                                            },
                                        ),
                                        href="/skill-certifications",
                                        style={"textDecoration": "none"},
                                    ),
                                    xs=12,
                                    sm=6,
                                    md=4,
                                    className="mb-4",
                                ),
                            ],
                            className="g-4",
                            style={"maxWidth": "1000px", "margin": "0 auto"},
                        ),
                    ],
                    className="py-4",
                    fluid=True,
                )
            ],
            style={"background": "#f8f9fa", "min-height": "100vh"},
        )
