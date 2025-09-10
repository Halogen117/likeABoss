import dash
from dash import callback, Input, Output, State, callback_context, html
from augen.app.layouts.communication import ModulePageLayout
from augen.common.constants import Constants
from augen.common.components import CommonLayouts
from augen.common.utils import (
    encode_image,
    format_conversation_for_model,
    format_chat_to_div_pairs,
)
from augen.common.core import LanguageModelManager
import os
from loguru import logger
from dash.dependencies import Input, Output, State, ALL

from augen.common.core import AudioDisplayer, AudioRecognizer

dash.register_page(__name__, path="/communication")

# Initialize model
api_key = os.getenv("OPENAI_API_KEY", "")
if not api_key:
    logger.error("OPENAI_API_KEY environment variable not set")
model = LanguageModelManager(api_key=api_key)
audio_disp = AudioDisplayer(
    access_key=os.getenv("AWS_ACCESS_KEY", ""),
    secret_key=os.getenv("AWS_SECRET_ACCESS_KEY", ""),
)
audio_rec = AudioRecognizer()
# Store current scenario description
current_scenario = {"description": ""}


def get_next_image(current_index):
    """
    Get next scenario image in sequence
    """
    next_index = (current_index + 1) % len(Constants.SCENARIO_IMG_KEYS)
    img_key = Constants.SCENARIO_IMG_KEYS[next_index]
    img_path = Constants.SCENARIO_DIR / f"{img_key}.png"
    img_desc = Constants.WORK_SCENARIO_IMAGE_DESCRIPTIONS[img_key]
    return encode_image(img_path), img_desc, next_index


def parse_user_input_and_call_api(user_input, conversation_history, play_audio=False):
    """
    Process user input, get response from GPT API, and update conversation history
    """
    # Add user message to conversation history
    conversation_history_updated = conversation_history.copy()
    conversation_history_updated.append({"role": "user", "content": user_input})

    # Format conversation history for the model
    conversation_text = format_conversation_for_model(
        current_scenario["description"],
        conversation_history_updated,
        user_input,
    )
    # print(conversation_text)
    # Get AI response
    response = model.call_model(conversation_text)

    # Play audio if enabled
    if play_audio:
        audio_disp.display_audio(response["content"].replace("#", ""))

    # Add AI response to conversation history
    conversation_history_updated.append(
        {"role": "assistant", "content": response["content"]}
    )

    return conversation_history_updated


# Get initial scenario
initial_img, initial_desc, _ = get_next_image(-1)  # Start with first image
current_scenario["description"] = initial_desc


layout = ModulePageLayout.get_layout()


@callback(
    [
        Output("scenario-image", "src"),
        Output("current-scenario-index", "data"),
        Output("chat-log", "children"),
        Output("chat-input", "value"),
        Output("mic-button", "style"),
        Output("recording-status", "children"),
        Output("conversation-history", "data"),
    ],
    [
        Input("next-button", "n_clicks"),
        Input("send-button", "n_clicks"),
        Input("mic-button", "n_clicks"),
        Input("_pages_location", "pathname"),
    ],
    [
        State("current-scenario-index", "data"),
        State("chat-input", "value"),
        State("chat-log", "children"),
        State("conversation-history", "data"),
        State("audio-feedback-toggle", "value"),
    ],
    prevent_initial_call=False,
)
def update_content(
    next_clicks,
    send_clicks,
    mic_clicks,
    pathname,
    current_index,
    user_input,
    current_chat,
    conversation_history,
    play_audio,
):
    """Combined callback for both scenario updates and chat"""
    if not pathname == "/communication":
        return (
            dash.no_update,
            dash.no_update,
            dash.no_update,
            dash.no_update,
            dash.no_update,
            dash.no_update,
            dash.no_update,
        )

    # Handle initial load
    if callback_context.triggered_id is None:
        initial_prompt = CommonLayouts.scenario_prompt()
        return initial_img, 0, [initial_prompt], "", {}, "", []

    triggered = callback_context.triggered[0]["prop_id"].split(".")[0]

    # Handle next scenario button
    if triggered == "next-button" or triggered == "_pages_location":
        img, desc, next_index = get_next_image(current_index)
        current_scenario["description"] = desc
        initial_prompt = CommonLayouts.scenario_prompt()
        return img, next_index, [initial_prompt], "", {}, "", []

    # Handle chat message
    elif triggered == "mic-button":
        # Check if this is the start or end of recording
        if mic_clicks is None or mic_clicks % 2 == 0:
            # Even clicks - mic is off
            return (
                dash.no_update,
                dash.no_update,
                dash.no_update,
                "",
                {},
                "",
                conversation_history,
            )
        else:
            # Odd clicks - mic is on, start recording
            # Record audio and convert it to text
            user_input = audio_rec.record_audio()
            if not user_input:
                # If no speech detected, prompt user to type their response
                audio_disp.display_audio(
                    "Speech cannot be detected. Please type in your response."
                )
                return (
                    dash.no_update,
                    dash.no_update,
                    dash.no_update,
                    "",
                    {},
                    "No speech detected",
                    conversation_history,
                )

            else:
                # Process user input and get updated conversation history
                new_conversation_history = parse_user_input_and_call_api(
                    user_input, conversation_history, play_audio
                )
                # build chat log and format to pairs
                formatted_chat = format_chat_to_div_pairs(
                    current_chat, new_conversation_history
                )
                return (
                    dash.no_update,
                    dash.no_update,
                    formatted_chat,
                    "",
                    {},
                    "",
                    new_conversation_history,
                )

    # Handle send button click
    elif triggered == "send-button" and user_input:
        # Process user input and get updated conversation history
        new_conversation_history = parse_user_input_and_call_api(
            user_input, conversation_history, play_audio
        )

        # build chat log and format to pairs
        formatted_chat = format_chat_to_div_pairs(
            current_chat, new_conversation_history
        )

        return (
            dash.no_update,
            dash.no_update,
            formatted_chat,
            "",
            {},
            "",
            new_conversation_history,
        )

    return (
        dash.no_update,
        dash.no_update,
        dash.no_update,
        dash.no_update,
        {},
        "",
        conversation_history,
    )


@callback(
    [
        Output("mic-button", "children"),
        Output("mic-button", "style", allow_duplicate=True),
        Output("recording-status", "children", allow_duplicate=True),
    ],
    Input("mic-button", "n_clicks"),
    prevent_initial_call=True,
)
def update_recording_state(n_clicks):
    """
    Handle microphone button state changes
    Swtiches to a red dot when recording
    and a microphone when clicked again
    """
    if n_clicks % 2 == 1:  # Odd clicks - recording is active
        return (
            html.I(className="fas fa-circle"),
            {"color": "#ff4444"},
            "Recording in progress...",
        )
    else:  # Even clicks - recording is done
        return (
            html.I(className="fas fa-microphone"),
            {},
            "",
        )


@callback(
    Output("send-button", "n_clicks", allow_duplicate=True),
    [Input("chat-input", "n_submit")],  # Triggered when Enter is pressed
    [
        State("chat-input", "value"),
        State("send-button", "n_clicks"),
    ],
    prevent_initial_call=True,
)
def submit_on_enter(n_submit, input_value, current_clicks):
    """
    For user convenience: trigger send button click at "Enter" & input exists
    """
    if n_submit and input_value and input_value.strip():
        # Increment the click count to trigger the main callback
        return (current_clicks or 0) + 1
    return dash.no_update
