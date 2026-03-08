import os

from dotenv import load_dotenv
from groq import Groq as GroqClient

load_dotenv()


class BrowserAgent:
    def __init__(self, api_key=None, client=None):
        # Accept a prebuilt client for testing, otherwise build from API key/env.
        if client is not None:
            self.client = client
            return

        resolved_api_key = api_key or os.getenv("GROQ_API_KEY")
        if not resolved_api_key:
            raise ValueError("GROQ_API_KEY is not set.")

        self.client = GroqClient(api_key=resolved_api_key)

    def ask_llm(self, question, model="llama-3.3-70b-versatile"):
        response = self.client.chat.completions.create(
            model=model,
            messages=[
                {"role": "system", "content": "You are an AI assistant."},
                {"role": "user", "content": question},
            ],
        )
        return response.choices[0].message.content


# test code
if __name__=="__main__":
    Groq = BrowserAgent()
    question="What is the capital of France?"
    response=Groq.ask_llm
    print(response(question))