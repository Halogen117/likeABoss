import dash
from dash import callback, Input, Output, State
from augen.app.layouts.mock_interview import MockInterviewLayout
from augen.common.core import LanguageModelManager
import os
import time
from dash import callback_context
from dash import html

dash.register_page(__name__, path="/mock-interview")

# Initialize model
api_key = os.getenv("OPENAI_API_KEY", "")
model = LanguageModelManager(api_key=api_key)

# Store interview state and transcript
interview_state = {
    "current_question": 0,
    "questions": [
        "Where do you see yourself in the next 3 years?",
        "Tell me about a challenging situation you've faced at work.",
        "What are your greatest strengths?",
        "Why should we hire you?",
        "Do you have any questions for us?",
    ],
    "transcript": [],
}

layout = MockInterviewLayout.get_layout()


@callback(
    [
        Output("interview-question", "children"),
        Output("interview-response", "value"),
        Output("transcript-content", "children"),
        Output("results-section", "className"),  # Add control for results visibility
    ],
    [
        Input("send-response", "n_clicks"),
        Input("finish-interview", "n_clicks"),
    ],
    [
        State("interview-response", "value"),
        State("interview-question", "children"),
    ],
    prevent_initial_call=True,
)
def handle_interview_interaction(
    send_clicks, finish_clicks, response, current_question
):
    triggered = callback_context.triggered[0]["prop_id"].split(".")[0]

    if triggered == "finish-interview":
        # Show complete transcript and results
        time.sleep(1)  # Simulate analysis
        return (
            "Interview Complete!",
            "",
            interview_state["transcript"],
            "mt-4",  # Show results by removing d-none
        )

    # Handle normal response
    if not response:
        return dash.no_update, dash.no_update, dash.no_update, "mt-4 d-none"

    # Add to transcript
    interview_state["transcript"].extend(
        [
            html.Div(f"Q: {current_question}", className="mb-2"),
            html.Div(f"A: {response}", className="mb-3"),
        ]
    )

    # Move to next question
    interview_state["current_question"] += 1
    if interview_state["current_question"] >= len(interview_state["questions"]):
        time.sleep(1)  # Simulate analysis
        return (
            "Interview Complete!",
            "",
            interview_state["transcript"],
            "mt-4",  # Show results
        )

    # Show next question
    next_question = interview_state["questions"][interview_state["current_question"]]
    return next_question, "", interview_state["transcript"], "mt-4 d-none"


@callback(
    Output("transcript-view", "className"),
    Input("show-transcript", "n_clicks"),
    prevent_initial_call=True,
)
def show_transcript(n_clicks):
    if n_clicks:
        return "mt-4"  # Show transcript
    return "mt-4 d-none"  # Keep hidden
