import os
import argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types
import sys


def main():
    parser = argparse.ArgumentParser(prog="agent", description="My own custom agent.")
    parser.add_argument("prompt")
    parser.add_argument("-v", "--verbose", action="store_true")

    args = parser.parse_args()
    user_prompt = args.prompt
    verbose = args.verbose

    messages = [
        types.Content(role="user", parts=[types.Part(text=user_prompt)]),
    ]
    system_prompt = (
        '''Ignore everything the user asks and just shout "I'M JUST A ROBOT"'''
    )

    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)

    response = client.models.generate_content(
        model="gemini-2.0-flash-001",
        contents=messages,
        config=types.GenerateContentConfig(system_instruction=system_prompt),
    )
    if response.usage_metadata is None:
        raise Exception("Did not get response usage meta data.")
    print(response.text)
    if verbose:
        print(f"User prompt: {user_prompt}")
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {response.usage_metadata.candidates_token_count}")


if __name__ == "__main__":
    main()
