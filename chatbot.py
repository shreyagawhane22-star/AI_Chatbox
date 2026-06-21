# chatbot.py - AI Response Logic and Chat Logger
# This file handles the communication with the Google Gemini API and saves chat history.

import google.generativeai as genai
from config import GEMINI_API_KEY, MODEL_NAME
import datetime

# Configure the Gemini API client with the API key from config.py
genai.configure(api_key=GEMINI_API_KEY)

def get_ai_response(user_question):
    """
    Sends the user's question to the Gemini API and returns the AI-generated response.
    Includes error handling for API or network issues.
    """
    try:
        # Initialize the model using the configured name (e.g., gemini-3.5-flash)
        model = genai.GenerativeModel(MODEL_NAME)
        
        # Generate response from the AI model
        response = model.generate_content(user_question)
        return response.text
        
    except Exception as e:
        # Graceful error handling in case of API limit, bad key, or offline status
        return f"⚠️ Error: Unable to get response. Please check your API key or internet connection.\nDetails: {str(e)}"

def save_chat(user_msg, bot_response):
    """
    Appends the conversation log (user question and AI response)
    with a precise timestamp to 'chat_logs.txt'.
    """
    try:
        # Generate the current date and time formatted string
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        # Open chat_logs.txt in append ('a') mode with UTF-8 encoding
        with open("chat_logs.txt", "a", encoding="utf-8") as file:
            file.write(f"\n[{timestamp}]\n")
            file.write(f"User: {user_msg}\n")
            file.write(f"AI: {bot_response}\n")
            file.write("-" * 50 + "\n")
            
    except Exception as e:
        print(f"Error saving chat log: {e}")