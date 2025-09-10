from dash import html
import dash_bootstrap_components as dbc
from augen.common.constants import Constants


class UnderConstructionLayout:
    @staticmethod
    def get_layout(title="This Feature"):
        return html.Div(
            dbc.Container(
                dbc.Row(
                    dbc.Col(
                        html.Div(
                            [
                                html.I(
                                    className="fas fa-hard-hat fa-4x mb-4",
                                    style={"color": Constants.COLOURS["primary"]},
                                ),
                                html.H2(
                                    f"{title} Page is Under Construction",
                                    className="mb-4",
                                ),
                                html.P(
                                    "We're working hard to bring you this feature. Check back soon!",
                                    className="text-muted mb-4",
                                    style={"fontSize": "1.2rem"},
                                ),
                                dbc.Button(
                                    [
                                        html.I(className="fas fa-arrow-left me-2"),
                                        "Go Back",
                                    ],
                                    style={
                                        "backgroundColor": Constants.COLOURS["primary"],
                                        "borderColor": Constants.COLOURS["primary"],
                                        "borderRadius": "20px",
                                        "padding": "10px 30px",
                                    },
                                    href="/employment",
                                ),
                            ],
                            className="text-center",
                        ),
                        className="d-flex align-items-center justify-content-center",
                        style={
                            "minHeight": "calc(100vh - 100px)"
                        },  # Account for margins
                    ),
                    className="h-100",
                ),
                fluid=True,
                className="h-100",
            ),
            style={
                "background": "#f8f9fa",
                "minHeight": "100vh",
                "display": "flex",
                "alignItems": "center",
                "justifyContent": "center",
            },
        )
