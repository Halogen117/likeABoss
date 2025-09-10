from openai import OpenAI
from augen.common.constants import Constants

from loguru import logger


class LanguageModelManager:
    """
    Core business logic and language model processing
    """

    def __init__(self, api_key: str, model: str = "gpt-4o-mini"):
        self.model = model
        self.key = api_key
        try:
            self.client = OpenAI(api_key=self.key)  # Initialize client with API key
        except Exception as e:
            logger.error(f"Failed to init OpenAI client: {str(e)}")
            self.client = None
        self.system_prompt = Constants.WORK_SCENARIO_PROMPT

    def call_model(self, text: str) -> dict:
        if not self.client:
            return {
                "content": "System Error: Unable to connect to AI service. Please try again later.",
                "error": True,
            }

        if not self.key:
            return {
                "content": "Configuration Error: API key not found. Please contact support.",
                "error": True,
            }

        if not text.strip():
            return {
                "content": "Please provide your analysis of the workplace scenario.",
                "error": True,
            }

        try:
            logger.info(f"Calling model: {self.model}")
            completion = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": self.system_prompt},
                    {"role": "user", "content": text},
                ],
                max_tokens=500,
            )
            # OpenAI's ChatCompletionMessage should be converted to dict for formatting consistency
            return {"content": completion.choices[0].message.content, "error": False}

        except Exception as e:
            error_msg = str(e).lower()
            if "rate limit" in error_msg:
                message = "Service is busy. Please wait a moment and try again."
            elif "invalid api key" in error_msg:
                message = "Authentication error. Please contact support."
            elif "model not found" in error_msg:
                message = "Selected AI model is currently unavailable. Please try again later."
            else:
                message = "An error occurred while processing your response. Please try again."

            logger.error(f"OpenAI API error: {str(e)}")
            return {"content": message, "error": True}

    def call_model_with_history(self, messages: list) -> dict:
        """
        Call model with a conversation history: this is to make it an intereactional chatbot rather than a one-time response
        """
        if not self.client:
            return {
                "content": "System Error: Unable to connect to AI service. Please try again later.",
                "error": True,
            }

        if not self.key:
            return {
                "content": "Configuration Error: API key not found. Please contact support.",
                "error": True,
            }

        try:
            logger.info(f"Calling model with conversation history: {self.model}")

            # Prepare messages with system prompt
            formatted_messages = [{"role": "system", "content": self.system_prompt}]

            # Add the rest of the messages
            for msg in messages:
                if msg["role"] == "system":
                    # For system messages, append to the system prompt
                    formatted_messages[0]["content"] += "\n\n" + msg["content"]
                else:
                    # For user and assistant messages, add as is
                    formatted_messages.append(msg)

            completion = self.client.chat.completions.create(
                model=self.model,
                messages=formatted_messages,
                max_tokens=500,
            )

            return {"content": completion.choices[0].message.content, "error": False}

        except Exception as e:
            error_msg = str(e).lower()
            if "rate limit" in error_msg:
                message = "Service is busy. Please wait a moment and try again."
            elif "invalid api key" in error_msg:
                message = "Authentication error. Please contact support."
            elif "model not found" in error_msg:
                message = "Selected AI model is currently unavailable. Please try again later."
            else:
                message = "An error occurred while processing your response. Please try again."

            logger.error(f"OpenAI API error: {str(e)}")
            return {"content": message, "error": True}


import speech_recognition as sr
import os


class AudioRecognizer:
    def __init__(self):

        # Initialize recognizer class (for recognizing the speech)
        self.rec = sr.Recognizer()
        self.rec.energy_threshold = 3000
        self.rec.pause_threshold = 1  # delay end by x seconds
        self.mic = sr.Microphone()

    def record_audio(self):
        # Continuously listen and provide feedback
        # attempt=0
        # while attempt<3:
        with self.mic as source:
            self.rec.adjust_for_ambient_noise(source, duration=1)
            try:
                audio_text = self.rec.listen(
                    source, timeout=3
                )  # timeout wait at the start
                response = self.rec.recognize_whisper(
                    audio_text
                )  # self.rec.recognize_google(audio_text)
                return response  # Exit loop if speech is captured successfully
            except (sr.WaitTimeoutError, sr.UnknownValueError) as e:
                logger.error("No speech detected. Please try again.", e)
                return False
            # attempt+=1


class AudioDisplayer:
    def __init__(self, access_key, secret_key):
        import boto3

        self.client = boto3.Session(
            aws_secret_access_key=secret_key,
            aws_access_key_id=access_key,
        ).client("polly")

    def display_audio(self, text):
        import threading

        # Start audio playback in a separate thread
        thread = threading.Thread(target=self._play_audio, args=(text,))
        thread.daemon = True  # Thread will exit when main program exits
        thread.start()

    def _play_audio(self, text):
        import pygame
        import io

        try:
            # Request speech synthesis from Polly
            response = self.client.synthesize_speech(
                Text=text,
                OutputFormat="mp3",
                VoiceId="Danielle",  # You can choose different voices like 'Matthew', 'Joanna', etc.
                Engine="neural",
            )
            # Get the audio stream and save it in memory
            audio_stream = response["AudioStream"].read()
            audio_file = io.BytesIO(audio_stream)

            # Initialize pygame mixer for audio playback
            pygame.mixer.init()

            # Load the audio file into pygame
            pygame.mixer.music.load(audio_file)

            # Play the audio directly
            pygame.mixer.music.play()

            # Wait until the audio finishes playing
            while pygame.mixer.music.get_busy():
                pygame.time.Clock().tick(10)  # Wait for the audio to finish

            # logger.info("Speech has been played.")

        except Exception as e:
            logger.error(f"An error occurred: {e}")
