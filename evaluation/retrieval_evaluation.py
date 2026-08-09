import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).parent.parent
sys.path.append(str(PROJECT_ROOT))

from retrieval.retriever import OlympicRetriever


TESTS = [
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

    retriever = OlympicRetriever()

    passed = 0

    print("\n==============================")
    print("RETRIEVAL EVALUATION")
    print("==============================")

    for i, test in enumerate(TESTS, start=1):

        question = test["question"]
        expected = test["expected"]

        print(f"\nTest {i}")
        print("------------------------------")
        print(f"Question: {question}")
        print(f"Expected: {expected}")

        results = retriever.retrieve(
            question,
            top_k=5
        )

        retrieved_names = []

        for result in results:

            metadata = result.payload["metadata"]

            retrieved_names.append(
                metadata["name"]
            )

        print(
            f"Retrieved: {retrieved_names}"
        )

        if expected in retrieved_names:

            print("Result: PASS")
            passed += 1

        else:

            print("Result: FAIL")

    total = len(TESTS)

    accuracy = (passed / total) * 100

    print("\n==============================")
    print("RETRIEVAL SUMMARY")
    print("==============================")

    print(f"Passed: {passed}/{total}")
    print(f"Retrieval Accuracy: {accuracy:.2f}%")