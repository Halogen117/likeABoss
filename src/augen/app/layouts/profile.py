from dash import html
import dash_bootstrap_components as dbc
from augen.common.constants import Constants
from augen.common.components import CommonLayouts


class ProfilePageLayout:
    def __init__(self):
        pass

    @staticmethod
    def get_layout():
        return html.Div(
            [
                dbc.Container(
                    [
                        dbc.Row(
                            dbc.Col(
                                [
                                    CommonLayouts.big_title("Your Profile"),
                                    CommonLayouts.medium_caption(
                                        "Manage your account and preferences"
                                    ),
                                ],
                                width={"size": 8, "offset": 2},
                            )
                        ),
                        dbc.Row(
                            dbc.Col(
                                dbc.Card(
                                    dbc.CardBody(
                                        [
                                            html.Div(
                                                html.I(
                                                    className="fas fa-user-circle fa-5x",
                                                    style={
                                                        "color": Constants.COLOURS[
                                                            "primary"
                                                        ]
                                                    },
                                                ),
                                                className="text-center mb-4",
                                            ),
                                            dbc.Row(
                                                [
                                                    dbc.Col(
                                                        [
                                                            html.H5("John Doe"),
                                                            html.P(
                                                                "jdoe@example.com",
                                                                className="text-muted",
                                                            ),
                                                        ],
                                                        className="text-center",
                                                    )
                                                ]
                                            ),
                                            html.Hr(),
                                            dbc.Row(
                                                [
                                                    dbc.Col(
                                                        [
                                                            html.H6(
                                                                "Profile Settings",
                                                                className="mb-3",
                                                            ),
                                                            html.P(
                                                                [
                                                                    html.I(
                                                                        className="fas fa-cog me-2"
                                                                    ),
                                                                    "Account preferences and settings will be available soon",
                                                                ],
                                                                className="text-muted small",
                                                            ),
                                                        ]
                                                    )
                                                ],
                                                className="mb-3",
                                            ),
                                            dbc.Button(
                                                [
                                                    html.I(
                                                        className="fas fa-edit me-2"
                                                    ),
                                                    "Edit Profile",
                                                ],
                                                color="primary",
                                                className="w-100",
                                                style={
                                                    "background-color": Constants.COLOURS[
                                                        "primary"
                                                    ],
                                                    "border-color": Constants.COLOURS[
                                                        "primary"
                                                    ],
                                                },
                                                disabled=True,
                                            ),
                                        ]
                                    ),
                                    className="border-0 shadow-sm",
                                    style={"border-radius": "12px"},
                                ),
                                width={"size": 6, "offset": 3},
                            )
                        ),
                    ],
                    className="py-4",
                )
            ],
            style={"background": "#f8f9fa", "min-height": "100vh"},
        )
