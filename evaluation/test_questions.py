import sys
import time
from pathlib import Path


# Add project root to Python path
PROJECT_ROOT = Path(__file__).parent.parent
sys.path.append(str(PROJECT_ROOT))

from generation.rag_pipeline import OlympicRAG


TEST_QUESTIONS = [
    {
        "question": "Who won India's first individual Olympic gold?",
        "expected": "Neeraj Chopra"
    },
    {
        "question": "Tell me about Neeraj Chopra",
        "expected": "Neeraj Chopra"
    },
    {
        "question": "Tell me about P. V. Sindhu",
        "expected": "P. V. Sindhu"
    },
    {
        "question": "Which athletes are from Haryana?",
        "expected": "Neeraj Chopra"
    },
    {
        "question": "Who is a badminton player from Telangana?",
        "expected": "P. V. Sindhu"
    },
    {
        "question": "Which athlete won a gold medal in javelin throw?",
        "expected": "Neeraj Chopra"
    }
]


if __name__ == "__main__":

    print("Initializing RAG for evaluation...")

    rag = OlympicRAG()

    print("\n==============================")
    print("RAG EVALUATION")
    print("==============================")

    passed = 0
    total_time=0

    for i, item in enumerate(
        TEST_QUESTIONS,
        start=1
    ):

        question = item["question"]
        expected = item["expected"]

        print(f"\nTest {i}")
        print("------------------------------")
        print(f"Question: {question}")
        print(f"Expected: {expected}")
        start_time = time.time()

        answer = rag.ask(question)

        elapsed_time = time.time() - start_time
        total_time += elapsed_time

        print(f"Response time: {elapsed_time:.2f} seconds")

        

        print(f"Answer: {answer}")

        # Simple keyword-based evaluation
        if expected.lower() in answer.lower():

            print("Result: PASS")
            passed += 1

        else:

            print("Result: FAIL")

    total = len(TEST_QUESTIONS)

    accuracy = (passed / total) * 100

    print("\n==============================")
    print("EVALUATION SUMMARY")
    print("==============================")

    print(f"Passed: {passed}/{total}")
    print(f"Accuracy on test set: {accuracy:.2f}%")
    average_time = total_time / total

    print(f"Average response time: {average_time:.2f} seconds")