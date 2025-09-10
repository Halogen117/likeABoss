import base64
import re
from dash import html
import dash_bootstrap_components as dbc
from augen.common.constants import Constants
from dash import dcc
from typing import List
from loguru import logger


def encode_image(image_path):
    with open(image_path, "rb") as image_file:
        encoded = base64.b64encode(image_file.read()).decode()
        return f"data:image/png;base64,{encoded}"


def parse_ai_response(response_text):
    """
    Parse AI response for beautifying with markdown
    """
    text = response_text.replace("`", "").replace("###template###", "").strip()

    # Add bold formatting to numbered section titles and ensure proper spacing
    text = re.sub(r"^(\d+)\.\s+(.*?)$", r"**\1. \2**\n", text, flags=re.MULTILINE)
    # Add extra line break after sections
    text = re.sub(r"\*\*\n", "**\n\n", text)

    return text


def format_ai_feedback(response_text):
    """
    Format AI feedback into a chat-like interface
    """
    # Split the response into user and AI parts
    parts = response_text.split("#$#")
    user_text = parts[0].strip()

    # Create the user message bubble
    user_message = html.Div(
        [
            html.Div(
                user_text,
                className="p-3 mb-2",
                style={
                    "backgroundColor": "#e9f5ff",
                    "borderRadius": "18px 18px 0 18px",
                    "maxWidth": "80%",
                    "alignSelf": "flex-end",
                    "boxShadow": "0 1px 2px rgba(0,0,0,0.1)",
                    "wordBreak": "break-word",
                },
            ),
        ],
        className="d-flex justify-content-end mb-3",
    )

    # Create the AI message bubble
    ai_message = html.Div(
        [
            html.Div(
                html.Img(
                    src=encode_image(Constants.LOGO),
                    style={"width": "30px", "height": "30px"},
                ),
                className="avatar-container me-2",
                style={
                    "backgroundColor": Constants.COLOURS["primary"],
                    "color": "white",
                    "borderRadius": "50%",
                    "width": "36px",
                    "height": "36px",
                    "display": "flex",
                    "alignItems": "center",
                    "justifyContent": "center",
                    "border": f"1px solid {Constants.COLOURS['primary']}",
                },
            ),
            html.Div(
                dcc.Markdown(
                    parse_ai_response(parts[1]),
                    className="mb-0",
                    style={"fontSize": "1rem"},
                ),
                className="p-3",
                style={
                    "backgroundColor": "#f0f2f5",
                    "borderRadius": "18px 18px 18px 0",
                    "maxWidth": "80%",
                    "boxShadow": "0 1px 2px rgba(0,0,0,0.1)",
                    "wordBreak": "break-word",
                },
            ),
        ],
        className="d-flex align-items-end mb-3",
    )

    return html.Div([user_message, ai_message], className="chat-message-pair")


def format_conversation_for_model(
    scenario_description, conversation_history, current_message
):
    """
    Format conversation history into a text prompt for GPT API call
    """
    conversation_text = f"Scenario Description: {scenario_description}\n\n"
    conversation_text += "Previous conversation:\n"

    for msg in conversation_history:
        role = "User" if msg["role"] == "user" else "AI Buddy"
        conversation_text += f"{role}: {msg['content']}\n\n"

    conversation_text += f"User's current message: {current_message}"

    return conversation_text


def format_chat_to_div_pairs(current_chat, new_conversation_history: List):
    # Build chat log directly
    formatted_chat = []
    if (
        current_chat
        and len(current_chat) > 0
        and isinstance(current_chat[0], dict)
        and "props" in current_chat[0]
    ):
        formatted_chat.append(current_chat[0])  # Keep the initial prompt

    for i in range(0, len(new_conversation_history), 2):
        if i + 1 < len(new_conversation_history):
            if (
                new_conversation_history[i]["role"] == "user"
                and new_conversation_history[i + 1]["role"] == "assistant"
            ):
                user_msg = new_conversation_history[i]["content"]
                ai_msg = new_conversation_history[i + 1]["content"]

                chat_pair = format_ai_feedback(f"{user_msg}#$#{ai_msg}")
                formatted_chat.append(chat_pair)

    return formatted_chat
