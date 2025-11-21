import os
from dotenv import load_dotenv
from google import genai
import sys


def main():
    if len(sys.argv) < 2:
        print("No prompt in parameters.")
        sys.exit(1)
    prompt = sys.argv[1]

    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)

    response = client.models.generate_content(
        model="gemini-2.0-flash-001",
        contents=prompt,
    )
    if response.usage_metadata is None:
        raise Exception("Did not get response usage meta data.")
    print(response.text)
    print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
    print(f"Response tokens: {response.usage_metadata.candidates_token_count}")


if __name__ == "__main__":
    main()
