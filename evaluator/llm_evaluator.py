import os

from groq import Groq
from dotenv import load_dotenv
load_dotenv()

class LLMEvaluator:
      def __init__(self, api_key=None, client=None):
            # Allow dependency injection for tests, otherwise build from API key.
            if client is not None:
                  self.client = client
                  return

            resolved_key = api_key or os.getenv("GROQ_API_KEY")
            if not resolved_key:
                  raise ValueError("GROQ_API_KEY is not set")

            self.client = Groq(api_key=resolved_key)

      def evaluate_response(self, question, expected_answer):
            prompt = """
You are an evaluator. Your task is to evaluate the response of an LLM to a question.
Question: {question}
Expected Answer: {expected_answer}

Return:
score: 1-10
reasoning: your reasoning for the score
""".format(question=question, expected_answer=expected_answer)

            response = self.client.chat.completions.create(
                  model="llama-3.3-70b-versatile",
                  messages=[
                        {"role": "user", "content": prompt},
                  ],
            )
            return response.choices[0].message.content


if __name__ == "__main__":
      evaluator = LLMEvaluator()
      question = "What is AI?"
      expected_answer = "AI is Artificial Intelligence"
      print(evaluator.evaluate_response(question, expected_answer))