import dash
from dash import html
import dash_bootstrap_components as dbc
from augen.common.constants import Constants
from augen.common.components import CommonLayouts
from augen.common.utils import encode_image


class HomePageLayout:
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
                                CommonLayouts.big_title("Learning Materials"),
                                width={"size": 10, "offset": 1},
                                className="mb-4",
                            )
                        ),
                        dbc.Row(
                            [
                                dbc.Col(
                                    dbc.NavLink(
                                        dbc.Card(
                                            [
                                                html.Div(
                                                    dbc.CardImg(
                                                        src=encode_image(
                                                            Constants.LEARNING_MATERIALS_IMAGES[
                                                                x
                                                            ][
                                                                "img_src"
                                                            ]
                                                        ),
                                                        top=True,
                                                        style={
                                                            "max-height": "200px",
                                                            "object-fit": "contain",
                                                            "width": "auto",
                                                            "padding": "10px",
                                                        },
                                                    ),
                                                    style={
                                                        "height": "180px",
                                                        "display": "flex",
                                                        "align-items": "center",
                                                        "justify-content": "center",
                                                    },
                                                ),
                                                dbc.CardBody(
                                                    html.H4(
                                                        Constants.LEARNING_MATERIALS_IMAGES[
                                                            x
                                                        ][
                                                            "text"
                                                        ],
                                                        className="text-center",
                                                        style={
                                                            "fontSize": "1.2rem",
                                                            "lineHeight": "1.2",
                                                            "height": "60px",
                                                            "display": "flex",
                                                            "alignItems": "center",
                                                            "justifyContent": "center",
                                                            "margin": "0",
                                                            "overflow": "hidden",
                                                            "textOverflow": "ellipsis",
                                                        },
                                                    ),
                                                    className="p-2",
                                                    style={"padding": "30px"},
                                                ),
                                            ],
                                            className="h-100 shadow-sm",
                                            style={
                                                "borderRadius": "10px",
                                                "height": "600px",
                                                "width": "100%",
                                                "maxWidth": "300px",
                                                "margin": "0 auto",
                                            },
                                        ),
                                        href=Constants.LEARNING_MATERIALS_IMAGES[x][
                                            "link"
                                        ],
                                        style={"textDecoration": "none"},
                                    ),
                                    xs=12,
                                    sm=6,
                                    md=4,
                                    className="mb-4",
                                )
                                for x in Constants.LEARNING_MATERIALS_IMAGES.keys()
                            ],
                            className="g-4",
                            style={"maxWidth": "950px", "margin": "0 auto"},
                        ),
                    ],
                    className="py-4",
                    fluid=True,
                )
            ],
            style={"background": "#f8f9fa", "min-height": "100vh"},
        )
