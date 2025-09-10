from dash import html
import dash_bootstrap_components as dbc
from augen.common.constants import Constants
from augen.common.components import CommonLayouts


class ProgressPageLayout:
    def __init__(self):
        self.primary_colour = Constants.COLOURS["primary"]

    @staticmethod
    def get_layout():
        return html.Div(
            [
                dbc.Container(
                    [
                        dbc.Row(
                            dbc.Col(
                                [
                                    CommonLayouts.big_title("Your Learning Journey"),
                                    CommonLayouts.medium_caption(
                                        "Track your progress and achievements"
                                    ),
                                ],
                                width={"size": 8, "offset": 2},
                            )
                        ),
                        # Stats Cards
                        dbc.Row(
                            [
                                dbc.Col(
                                    dbc.Card(
                                        dbc.CardBody(
                                            [
                                                html.I(
                                                    className="fas fa-tasks fa-2x mb-3",
                                                    style={
                                                        "color": Constants.COLOURS[
                                                            "primary"
                                                        ]
                                                    },
                                                ),
                                                html.H3("12", className="mb-2"),
                                                html.P(
                                                    "Scenarios Completed",
                                                    className="text-muted",
                                                ),
                                            ],
                                            className="text-center",
                                        ),
                                        className="border-0 shadow-sm h-100",
                                        style={"border-radius": "12px"},
                                    ),
                                    md=4,
                                    className="mb-4",
                                ),
                                dbc.Col(
                                    dbc.Card(
                                        dbc.CardBody(
                                            [
                                                html.I(
                                                    className="fas fa-star fa-2x mb-3",
                                                    style={
                                                        "color": Constants.COLOURS[
                                                            "primary"
                                                        ]
                                                    },
                                                ),
                                                html.H3("85%", className="mb-2"),
                                                html.P(
                                                    "Average Score",
                                                    className="text-muted",
                                                ),
                                            ],
                                            className="text-center",
                                        ),
                                        className="border-0 shadow-sm h-100",
                                        style={"border-radius": "12px"},
                                    ),
                                    md=4,
                                    className="mb-4",
                                ),
                                dbc.Col(
                                    dbc.Card(
                                        dbc.CardBody(
                                            [
                                                html.I(
                                                    className="fas fa-clock fa-2x mb-3",
                                                    style={
                                                        "color": Constants.COLOURS[
                                                            "primary"
                                                        ]
                                                    },
                                                ),
                                                html.H3("4.5h", className="mb-2"),
                                                html.P(
                                                    "Time Invested",
                                                    className="text-muted",
                                                ),
                                            ],
                                            className="text-center",
                                        ),
                                        className="border-0 shadow-sm h-100",
                                        style={"border-radius": "12px"},
                                    ),
                                    md=4,
                                    className="mb-4",
                                ),
                            ],
                            className="mb-4",
                        ),
                        # Coming Soon Message
                        dbc.Row(
                            dbc.Col(
                                dbc.Card(
                                    dbc.CardBody(
                                        [
                                            html.I(
                                                className="fas fa-chart-line fa-3x mb-3",
                                                style={
                                                    "color": Constants.COLOURS[
                                                        "primary"
                                                    ]
                                                },
                                            ),
                                            html.H4(
                                                "Detailed Analytics Coming Soon",
                                                className="mb-3",
                                            ),
                                            html.P(
                                                "We're working on comprehensive progress tracking and detailed performance analytics.",
                                                className="text-muted",
                                            ),
                                        ],
                                        className="text-center",
                                    ),
                                    className="border-0 shadow-sm",
                                    style={"border-radius": "12px"},
                                ),
                                width={"size": 8, "offset": 2},
                            )
                        ),
                    ],
                    className="py-4",
                )
            ],
            style={"background": "#f8f9fa", "min-height": "100vh"},
        )
