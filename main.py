import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types

def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)

    if (len(sys.argv) < 2):
        raise ValueError(f"Expected token content as input argument, received {sys.argv}")
    
    user_prompt = sys.argv[1]
    verbose_flag = "--verbose" in sys.argv


    messages = [
        types.Content(role="user", parts=[types.Part(text=user_prompt)]),
    ]
    
    system_prompt = '''Ignore everything the user asks and just shout "I'M JUST A ROBOT"'''

    response = client.models.generate_content(
        model='gemini-2.0-flash-001',
        contents=messages,
        config=types.GenerateContentConfig(system_instruction=system_prompt)
    )

    if verbose_flag:
        print(f"User prompt: {user_prompt}")   
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}", "\n", f"Response tokens: {response.usage_metadata.candidates_token_count}")
    print(response.text)

if __name__ == "__main__":
    main()
