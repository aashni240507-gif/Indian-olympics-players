import pandas as pd
import json
from pathlib import Path


def load_olympic_data(file_path: str):
    """
    Load the Indian Olympic Players Excel dataset
    and convert each row into a structured document.
    """

    df = pd.read_excel(file_path)

    documents = []

    for _, row in df.iterrows():

        document = {
            "content": f"""
Name: {row['Name']}

Sport: {row['Sport']}

Event: {row['Event']}

Olympic Medals: {row['Olympic Medal(s)']}

Games (Year): {row['Games (Year)']}

Home State: {row['Home State']}

Born: {row['Born']}

Background:
{row['Background']}
""".strip(),

            "metadata": {
                "name": str(row["Name"]),
                "sport": str(row["Sport"]),
                "event": str(row["Event"]),
                "medals": str(row["Olympic Medal(s)"]),
                "games": str(row["Games (Year)"]),
                "home_state": str(row["Home State"]),
                "born": str(row["Born"])
            }
        }

        documents.append(document)

    return documents


if __name__ == "__main__":

    # Dataset path
    file_path = Path(__file__).parent.parent / "data" / "Indian_Olympic_Players.xlsx"

    # Output path
    output_path = Path(__file__).parent.parent / "data" / "olympic_documents.json"

    # Load Excel data
    documents = load_olympic_data(str(file_path))

    # Save documents as JSON
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(documents, f, indent=4, ensure_ascii=False)

    print(f"Number of documents created: {len(documents)}")
    print(f"Documents saved to: {output_path}")

    # Display first document
    print("\n--- FIRST DOCUMENT ---\n")
    print(documents[0]["content"])

    print("\n--- METADATA ---\n")
    print(documents[0]["metadata"])