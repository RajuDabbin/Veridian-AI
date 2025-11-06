import os
import google.generativeai as genai
from dotenv import load_dotenv

class GeminiChatbot:
    def __init__(self):
        load_dotenv()
        self.api_key = os.getenv('GEMINI_API_KEY')
        
        if not self.api_key:
            raise ValueError("GEMINI_API_KEY not found in environment variables")
        
        genai.configure(api_key=self.api_key)
        self.model = genai.GenerativeModel('gemini-2.0-flash')
    
    def send_message(self, prompt):
        try:
            response = self.model.generate_content(prompt)
            return response.text
        except Exception as e:
            return f"Error: {str(e)}"

def main():
    try:
        chatbot = GeminiChatbot()
        print("Gemini API initialized successfully!")
        
        # Test prompt
        test_response = chatbot.send_message("Hello! Can you introduce yourself?")
        print(f"Test response: {test_response}")
        
    except ValueError as e:
        print(f"Configuration error: {e}")
    except Exception as e:
        print(f"Unexpected error: {e}")

if __name__ == "__main__":
    main()