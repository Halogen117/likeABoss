from dash import html
import dash_bootstrap_components as dbc
from augen.common.constants import Constants
from augen.common.utils import encode_image
from augen.common.components import CommonLayouts


class ForumPageLayout:
    @staticmethod
    def get_thread_card(avatar_src, title, content):
        return dbc.Card(
            dbc.CardBody(
                [
                    dbc.Row(
                        [
                            # Avatar column
                            dbc.Col(
                                html.Img(
                                    src=avatar_src,
                                    style={
                                        "width": "50px",
                                        "height": "50px",
                                        "borderRadius": "50%",
                                    },
                                ),
                                width="auto",
                            ),
                            # Content column
                            dbc.Col(
                                [
                                    html.H5(title, className="mb-2"),
                                    html.P(
                                        content,
                                        className="text-muted",
                                        style={"fontSize": "0.9rem"},
                                    ),
                                ]
                            ),
                        ],
                        align="center",
                    ),
                ]
            ),
            className="mb-3 border-0 shadow-sm",
            style={"borderRadius": "10px"},
        )

    @staticmethod
    def get_layout():
        return html.Div(
            [
                dbc.Container(
                    [
                        dbc.Row(
                            dbc.Col(
                                CommonLayouts.big_title("Forum"),
                                width={"size": 10, "offset": 1},
                                className="mb-4",
                            )
                        ),
                        # Top input section
                        dbc.Row(
                            [
                                dbc.Col(
                                    html.Img(
                                        src=encode_image(Constants.LOGO),
                                        style={
                                            "width": "40px",
                                            "height": "40px",
                                            "borderRadius": "50%",
                                        },
                                    ),
                                    width="auto",
                                ),
                                dbc.Col(
                                    dbc.Input(
                                        placeholder="Type something",
                                        style={
                                            "borderRadius": "20px",
                                            "backgroundColor": "white",
                                        },
                                    ),
                                ),
                                dbc.Col(
                                    html.I(
                                        className="fas fa-paper-plane",
                                        style={
                                            "fontSize": "20px",
                                            "cursor": "pointer",
                                            "color": Constants.COLOURS["primary"],
                                        },
                                    ),
                                    width="auto",
                                ),
                            ],
                            align="center",
                            className="mb-4 g-2",
                        ),
                        # Forum threads
                        dbc.Row(
                            [
                                dbc.Col(
                                    [
                                        ForumPageLayout.get_thread_card(
                                            encode_image(
                                                Constants.LEARNING_MATERIALS_IMAGES[
                                                    "communication"
                                                ]["img_src"]
                                            ),
                                            "[Thread] Tips for communication!",
                                            "Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Quis ipsum suspendisse ultrices gravida. Risus commodo viverra maecenas accumsan lacus vel facilisis.",
                                        ),
                                        ForumPageLayout.get_thread_card(
                                            encode_image(Constants.LOGO),
                                            "Does anyone need an interview practice buddy",
                                            "Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Quis ipsum suspendisse ultrices gravida. Risus commodo viverra maecenas accumsan lacus vel facilisis.",
                                        ),
                                    ],
                                    width=8,
                                ),
                                # Right sidebar
                                dbc.Col(
                                    [
                                        html.H5("Connect", className="mb-3"),
                                        *[
                                            dbc.Row(
                                                [
                                                    dbc.Col(
                                                        html.Img(
                                                            src=encode_image(
                                                                Constants.LOGO
                                                            ),
                                                            style={
                                                                "width": "40px",
                                                                "height": "40px",
                                                                "borderRadius": "50%",
                                                            },
                                                        ),
                                                        width="auto",
                                                    ),
                                                    dbc.Col(
                                                        html.Div(
                                                            style={
                                                                "width": "100px",
                                                                "height": "8px",
                                                                "backgroundColor": Constants.COLOURS[
                                                                    "highlight"
                                                                ],
                                                                "borderRadius": "4px",
                                                            }
                                                        ),
                                                        className="d-flex align-items-center",
                                                    ),
                                                ],
                                                align="center",
                                                className="mb-3",
                                            )
                                            for _ in range(3)
                                        ],
                                        html.H5("Channels", className="mb-3 mt-4"),
                                        *[
                                            dbc.Row(
                                                [
                                                    dbc.Col(
                                                        html.Img(
                                                            src=encode_image(
                                                                img["img_src"]
                                                            ),
                                                            style={
                                                                "width": "40px",
                                                                "height": "40px",
                                                                "borderRadius": "50%",
                                                            },
                                                        ),
                                                        width="auto",
                                                    ),
                                                    dbc.Col(
                                                        html.Div(
                                                            style={
                                                                "width": "100px",
                                                                "height": "8px",
                                                                "backgroundColor": Constants.COLOURS[
                                                                    "highlight"
                                                                ],
                                                                "borderRadius": "4px",
                                                            }
                                                        ),
                                                        className="d-flex align-items-center",
                                                    ),
                                                ],
                                                align="center",
                                                className="mb-3",
                                            )
                                            for img in list(
                                                Constants.LEARNING_MATERIALS_IMAGES.values()
                                            )[:3]
                                        ],
                                    ],
                                    width=4,
                                ),
                            ]
                        ),
                    ],
                    fluid=True,
                    className="py-4",
                ),
            ],
            style={"background": "#f8f9fa", "minHeight": "100vh"},
        )
