import os

from dotenv import load_dotenv
from groq import Groq


# Load variables from .env
load_dotenv()


class OlympicLLM:

    def __init__(self):

        api_key = os.getenv("GROQ_API_KEY")

        if not api_key:
            raise ValueError(
                "GROQ_API_KEY not found in .env file."
            )

        self.client = Groq(
            api_key=api_key
        )

        self.model = "llama-3.3-70b-versatile"

    def generate(self, prompt):

        response = self.client.chat.completions.create(
            model=self.model,

            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],

            temperature=0
        )

        return response.choices[0].message.content


if __name__ == "__main__":

    llm = OlympicLLM()

    response = llm.generate(
        "What is Retrieval-Augmented Generation (RAG)? Explain in one sentence."
    )

    print("\nLLM Response:")
    print(response)