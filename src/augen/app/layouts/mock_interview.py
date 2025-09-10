from dash import html, dcc
import dash_bootstrap_components as dbc
from augen.common.constants import Constants
from augen.common.utils import encode_image
from augen.common.components import CommonLayouts


class MockInterviewLayout:
    @staticmethod
    def get_layout():
        main_content = [
            # White background card containing interview interface
            CommonLayouts.content_card(
                [
                    # Main interview area
                    html.Div(
                        [
                            # Left side - Interviewer
                            html.Div(
                                html.Img(
                                    src=encode_image(Constants.MOCK_INTERVIEW_IMAGE),
                                    style={
                                        "width": "400px",
                                        "height": "auto",
                                        "marginBottom": "-150px",
                                    },
                                ),
                                style={
                                    "flex": "1.0",
                                    "display": "flex",
                                    "justifyContent": "center",
                                    "alignItems": "center",
                                    "padding": "5px",
                                },
                            ),
                            # Right side - Camera feed
                            html.Div(
                                [
                                    html.Div(
                                        style={
                                            "background": Constants.COLOURS["accent"],
                                            "width": "500px",
                                            "height": "350px",
                                            "borderRadius": "10px",
                                            "display": "flex",
                                            "alignItems": "center",
                                            "justifyContent": "center",
                                            "marginLeft": "auto",
                                        },
                                        children=[
                                            html.Div(
                                                [
                                                    html.I(
                                                        className="fas fa-user fa-3x mb-2",
                                                        style={
                                                            "color": Constants.COLOURS[
                                                                "primary"
                                                            ]
                                                        },
                                                    ),
                                                    html.Div(
                                                        "Interviewee Cam",
                                                        style={
                                                            "color": Constants.COLOURS[
                                                                "primary"
                                                            ],
                                                            "fontSize": "0.9rem",
                                                        },
                                                    ),
                                                ],
                                                className="text-center",
                                            )
                                        ],
                                    ),
                                ],
                                style={
                                    "padding": "20px",
                                    "display": "flex",
                                    "justifyContent": "flex-end",
                                    "flex": "1.2",
                                },
                            ),
                        ],
                        style={
                            "display": "flex",
                        },
                    ),
                    # Text log area
                    html.Div(
                        [
                            # Header
                            html.Div(
                                [
                                    html.Div(
                                        "Interviewer (AI)",
                                        style={
                                            "fontWeight": "500",
                                            "color": Constants.COLOURS["primary"],
                                        },
                                    ),
                                    html.Div("Text Log", style={"color": "#6c757d"}),
                                ],
                                className="d-flex justify-content-between p-2",
                                style={
                                    "backgroundColor": Constants.COLOURS["accent"],
                                    "borderRadius": "10px 10px 0 0",
                                },
                            ),
                            # Question display
                            html.Div(
                                id="interview-question",
                                children="[Example] Where do you see yourself in the next 3 years?",
                                className="p-3",
                                style={
                                    "backgroundColor": Constants.DEFAULT_BG[
                                        "background"
                                    ],
                                    "minHeight": "100px",
                                },
                            ),
                        ],
                        style={
                            "margin": "20px",
                            "border": "1px solid rgba(0,0,0,0.1)",
                            "borderRadius": "10px",
                        },
                    ),
                    # Input area with finish button
                    html.Div(
                        [
                            dbc.Row(
                                [
                                    # Input group on the left
                                    dbc.Col(
                                        [
                                            dbc.InputGroup(
                                                [
                                                    html.Div(
                                                        html.I(
                                                            className="fas fa-microphone"
                                                        ),
                                                        className="input-group-text",
                                                        style={
                                                            "backgroundColor": Constants.DEFAULT_BG[
                                                                "background"
                                                            ],
                                                            "border": "none",
                                                        },
                                                    ),
                                                    dbc.Input(
                                                        id="interview-response",
                                                        placeholder="Type reply here...",
                                                        style={
                                                            "border": "none",
                                                            "backgroundColor": Constants.DEFAULT_BG[
                                                                "background"
                                                            ],
                                                        },
                                                    ),
                                                    dbc.Button(
                                                        html.I(
                                                            className="fas fa-paper-plane"
                                                        ),
                                                        id="send-response",
                                                        style={
                                                            "backgroundColor": Constants.DEFAULT_BG[
                                                                "background"
                                                            ],
                                                            "border": "none",
                                                            "color": Constants.COLOURS[
                                                                "primary"
                                                            ],
                                                        },
                                                    ),
                                                ]
                                            ),
                                        ],
                                        width=9,
                                    ),
                                    # Finish button on the right
                                    dbc.Col(
                                        [
                                            dbc.Button(
                                                "Finish Interview",
                                                id="finish-interview",
                                                className="w-100",
                                                style={
                                                    "borderRadius": "20px",
                                                    "backgroundColor": Constants.COLOURS[
                                                        "primary"
                                                    ],
                                                    "borderColor": Constants.COLOURS[
                                                        "primary"
                                                    ],
                                                    "color": Constants.COLOURS[
                                                        "text_light"
                                                    ],
                                                },
                                            ),
                                        ],
                                        width=3,
                                    ),
                                ],
                                align="center",
                            ),
                        ],
                        className="px-4 py-3",
                        style={
                            "backgroundColor": Constants.DEFAULT_BG["background"],
                            "borderTop": "1px solid rgba(0,0,0,0.1)",
                        },
                    ),
                    # Text log link
                    html.Div(
                        [
                            html.Div(
                                [
                                    "Good job! ",
                                    html.A(
                                        "Click here",
                                        href="#",
                                        id="show-transcript",
                                        className="text-primary",
                                    ),
                                    " for text specific feedback via transcript",
                                ],
                                className="mb-0",
                            ),
                        ],
                        className="p-3 bg-light border-top",
                    ),
                ]
            ),
            # Results section (initially hidden)
            CommonLayouts.content_card(
                [
                    dbc.Row(
                        [
                            # Left side - Interviewer image
                            dbc.Col(
                                [
                                    html.Img(
                                        src=encode_image(
                                            Constants.MOCK_INTERVIEW_IMAGE
                                        ),
                                        style={
                                            "width": "200px",
                                            "height": "auto",
                                            "marginTop": "50px",
                                            "marginBottom": "-150px",
                                        },
                                    ),
                                ],
                                width=4,
                                className="text-center",
                            ),
                            # Right side - Review parameters
                            dbc.Col(
                                [
                                    html.H4("Review", className="mb-4"),
                                    html.Div(
                                        [
                                            html.Div(
                                                "Parameter 01 (eye contact)",
                                                className="mb-1",
                                            ),
                                            dbc.Progress(value=75, className="mb-3"),
                                        ]
                                    ),
                                    html.Div(
                                        [
                                            html.Div(
                                                "Parameter 02 (Accuracy)",
                                                className="mb-1",
                                            ),
                                            dbc.Progress(value=60, className="mb-3"),
                                        ]
                                    ),
                                    html.Div(
                                        [
                                            html.Div(
                                                "Parameter 03 (Body Language)",
                                                className="mb-1",
                                            ),
                                            dbc.Progress(value=90, className="mb-3"),
                                        ]
                                    ),
                                    html.Div(
                                        html.Strong("Points: 85"),
                                        className="text-end mt-4",
                                    ),
                                ],
                                width=8,
                            ),
                        ],
                        className="p-4",
                    ),
                ],
                extra_classes="mt-4 d-none",
                card_id="results-section",
            ),
            # Transcript view (initially hidden)
            CommonLayouts.content_card(
                [
                    html.Div(
                        [
                            html.Div("Interview Transcript", className="fw-bold mb-3"),
                            html.Div(id="transcript-content", className="p-3"),
                        ],
                        className="p-4",
                    ),
                ],
                extra_classes="mt-4 d-none",
                card_id="transcript-view",
            ),
            # Loading spinner
            dbc.Spinner(
                html.Div(id="loading-placeholder"),
                color=Constants.COLOURS["primary"],
                type="border",
                fullscreen=True,
            ),
        ]

        return CommonLayouts.page_container(
            title="Mock Interview Simulator",
            subtitle="Employment Tools",
            children=main_content,
        )
