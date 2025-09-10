from dash import html, dcc
import dash_bootstrap_components as dbc
from augen.common.constants import Constants
from augen.common.utils import encode_image
from augen.common.components import CommonLayouts


class ModulePageLayout:
    @staticmethod
    def get_layout():
        return html.Div(
            [
                # Store for scenario index
                dcc.Store(id="current-scenario-index", data=0, storage_type="session"),
                # Store for user input
                dcc.Store(id="comm-user-input-store", storage_type="memory"),
                # Store for conversation history
                dcc.Store(id="conversation-history", data=[], storage_type="session"),
                # Breadcrumb and main content container
                dbc.Container(
                    [
                        dbc.Breadcrumb(
                            items=[
                                {"label": "Learning Materials", "href": "/"},
                                {"label": "Communication Module 1", "active": True},
                            ],
                            className="pt-3",
                        ),
                        html.H2("Communication Module 01", className="mb-4"),
                    ],
                    fluid=True,
                ),
                # Main content
                dbc.Container(
                    [
                        dbc.Card(
                            [
                                # Content area with AI buddy and scenario
                                dbc.Row(
                                    [
                                        # AI Buddy image column
                                        dbc.Col(
                                            html.Div(
                                                html.Img(
                                                    src=encode_image(
                                                        Constants.AI_BUDDY_IMAGE
                                                    ),
                                                    style={
                                                        "width": "180px",
                                                        "height": "auto",
                                                    },
                                                ),
                                                className="h-100 d-flex align-items-center justify-content-center",
                                                style={"padding": "10px"},
                                            ),
                                            width=3,
                                            style={
                                                "backgroundColor": Constants.COLOURS[
                                                    "accent"
                                                ],
                                                "display": "flex",
                                                "alignItems": "center",
                                                "justifyContent": "center",
                                            },
                                        ),
                                        # Scenario image area with background
                                        dbc.Col(
                                            html.Div(
                                                [
                                                    html.Img(
                                                        id="scenario-image",
                                                        className="img-fluid mb-3",
                                                        style={
                                                            "max-height": "400px",
                                                            "width": "auto",
                                                            "margin": "0 auto",
                                                            "display": "block",
                                                        },
                                                    ),
                                                    dbc.Button(
                                                        [
                                                            html.I(
                                                                className="fas fa-sync-alt me-2"
                                                            ),
                                                            "Next Scenario",
                                                        ],
                                                        id="next-button",
                                                        style={
                                                            "backgroundColor": Constants.COLOURS[
                                                                "primary"
                                                            ],
                                                            "borderColor": Constants.COLOURS[
                                                                "primary"
                                                            ],
                                                            "borderRadius": "25px",
                                                            "padding": "10px 25px",
                                                            "fontWeight": "500",
                                                            "boxShadow": "0 2px 4px rgba(0, 0, 0, 0.1)",
                                                        },
                                                        className="mb-3",
                                                    ),
                                                ],
                                                style={
                                                    "backgroundColor": Constants.COLOURS[
                                                        "accent"
                                                    ],
                                                    "height": "100%",
                                                    "display": "flex",
                                                    "flexDirection": "column",
                                                    "alignItems": "center",
                                                    "justifyContent": "center",
                                                    "padding": "10px",
                                                },
                                            ),
                                            width=9,
                                        ),
                                    ],
                                    className="g-0",
                                    style={
                                        "minHeight": "500px"
                                    },  # Ensure consistent height
                                ),
                                # Chat interface
                                dbc.Card(
                                    [
                                        dbc.Row(
                                            [
                                                dbc.Col(
                                                    html.H5(
                                                        "AI Buddy", className="mb-0"
                                                    ),
                                                    width=2,
                                                    className="bg-light",
                                                ),
                                                dbc.Col(
                                                    html.H5(
                                                        "Text Log",
                                                        className="mb-0 text-end",
                                                    ),
                                                    width=10,
                                                    className="bg-light",
                                                ),
                                            ],
                                            className="p-2 border-bottom",
                                        ),
                                        # Chat content area with scrolling and loading spinner
                                        dbc.Row(
                                            dbc.Col(
                                                [
                                                    dcc.Loading(
                                                        id="loading-chat",
                                                        type="circle",
                                                        color=Constants.COLOURS[
                                                            "primary"
                                                        ],
                                                        children=[
                                                            html.Div(
                                                                id="chat-log",
                                                                className="chat-messages",
                                                                style={
                                                                    "height": "400px",
                                                                    "overflowY": "auto",
                                                                    "padding": "15px",
                                                                    "display": "flex",
                                                                    "flexDirection": "column",
                                                                    "gap": "15px",
                                                                    "backgroundColor": "#f8f9fa",
                                                                    "borderRadius": "10px 10px 0 0",
                                                                },
                                                            ),
                                                        ],
                                                    ),
                                                    html.Div(
                                                        [
                                                            dbc.InputGroup(
                                                                [
                                                                    CommonLayouts.common_button(
                                                                        id="mic-button",
                                                                        icon="fa-microphone",
                                                                        color="accent",
                                                                    ),
                                                                    dbc.Input(
                                                                        id="chat-input",
                                                                        placeholder="Type your response here...",
                                                                        type="text",
                                                                        className="border-0 shadow-none",
                                                                        style={
                                                                            "fontSize": "1rem"
                                                                        },
                                                                    ),
                                                                    CommonLayouts.common_button(
                                                                        id="send-button",
                                                                        icon="fa-paper-plane",
                                                                        color="primary",
                                                                    ),
                                                                ],
                                                                className="mb-3",
                                                            ),
                                                            html.Div(
                                                                id="recording-status",
                                                                className="text-muted small",
                                                                style={
                                                                    "height": "20px"
                                                                },
                                                            ),
                                                            dbc.Form(
                                                                [
                                                                    dbc.Switch(
                                                                        id="audio-feedback-toggle",
                                                                        label="Play audio feedback",
                                                                        value=False,
                                                                        className="custom-switch",
                                                                    ),
                                                                ],
                                                                className="mb-0",
                                                            ),
                                                        ],
                                                        className="p-3 bg-light",
                                                        style={
                                                            "borderRadius": "0 0 10px 10px",
                                                            "borderTop": "1px solid rgba(0,0,0,0.1)",
                                                        },
                                                    ),
                                                ],
                                                className="chat-container shadow-sm",
                                                style={
                                                    "border": "1px solid rgba(0,0,0,0.1)",
                                                    "borderRadius": "10px",
                                                    "backgroundColor": "white",
                                                },
                                            ),
                                        ),
                                    ],
                                    className="mt-0 border-0",
                                    style={
                                        "background": Constants.DEFAULT_BG["background"]
                                    },
                                ),
                            ],
                            className="border-0 shadow-sm",
                            style={"background": Constants.DEFAULT_BG["background"]},
                        ),
                    ],
                    className="py-3",
                    fluid=True,
                ),
                html.Div(id="audio-trigger", style={"display": "none"}),
            ],
            style={
                "background": Constants.DEFAULT_BG["background"],
                "minHeight": "100vh",
            },
        )
