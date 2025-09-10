from dash import html
import dash_bootstrap_components as dbc
from augen.common.constants import Constants
from augen.common.components import CommonLayouts


class SettingsPageLayout:
    @staticmethod
    def get_layout():
        return html.Div(
            [
                dbc.Container(
                    [
                        dbc.Row(
                            dbc.Col(
                                CommonLayouts.big_title("Settings"),
                                width={"size": 10, "offset": 1},
                                className="mb-4",
                            )
                        ),
                        dbc.Row(
                            dbc.Col(
                                dbc.Card(
                                    [
                                        dbc.CardHeader(
                                            html.H4(
                                                "General Settings", className="mb-0"
                                            )
                                        ),
                                        dbc.CardBody(
                                            [
                                                dbc.Form(
                                                    [
                                                        dbc.Row(
                                                            [
                                                                dbc.Label("Theme"),
                                                                dbc.Select(
                                                                    options=[
                                                                        {
                                                                            "label": "Light",
                                                                            "value": "light",
                                                                        },
                                                                        {
                                                                            "label": "Dark",
                                                                            "value": "dark",
                                                                        },
                                                                    ],
                                                                    value="light",
                                                                    id="theme-select",
                                                                ),
                                                            ],
                                                            className="mb-3",
                                                        ),
                                                        dbc.Row(
                                                            [
                                                                dbc.Label("Language"),
                                                                dbc.Select(
                                                                    options=[
                                                                        {
                                                                            "label": "English",
                                                                            "value": "en",
                                                                        },
                                                                        {
                                                                            "label": "Chinese",
                                                                            "value": "cn",
                                                                        },
                                                                    ],
                                                                    value="en",
                                                                    id="language-select",
                                                                ),
                                                            ],
                                                            className="mb-3",
                                                        ),
                                                        dbc.Button(
                                                            "Save Changes",
                                                            id="save-settings",
                                                            style={
                                                                "backgroundColor": Constants.COLOURS[
                                                                    "primary"
                                                                ],
                                                                "borderColor": Constants.COLOURS[
                                                                    "primary"
                                                                ],
                                                            },
                                                            className="mt-3",
                                                        ),
                                                    ]
                                                )
                                            ]
                                        ),
                                    ],
                                    className="shadow-sm",
                                ),
                                width={"size": 8, "offset": 2},
                            )
                        ),
                    ],
                    className="py-4",
                    fluid=True,
                )
            ],
            style={"background": "#f8f9fa", "minHeight": "100vh"},
        )
