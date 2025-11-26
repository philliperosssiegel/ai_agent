import os
import sys

from dotenv import load_dotenv
from google import genai
from google.genai import types

from call_function import call_function, available_functions
from prompts import system_prompt

def generate_content(client, messages, verbose):
    
    try:

        loop_limiter = 20
        while loop_limiter > 0:

            response = client.models.generate_content(
                model='gemini-2.0-flash-001',
                contents=messages,
                config=types.GenerateContentConfig(
                        tools=[available_functions],
                        system_instruction=system_prompt
                    )
            )

            for candidate in response.candidates:
                messages.append(candidate.content)

            if verbose:
                print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}", "\n", f"Response tokens: {response.usage_metadata.candidates_token_count}")
            
            if not response.function_calls and response.text:
                return response.text
            
            function_response_parts_ls = []
            for function_call_part in response.function_calls:
                function_call_part_result = call_function(function_call_part, verbose)

                if not function_call_part_result.parts or not function_call_part_result.parts[0].function_response:
                    raise Exception(f"Unexpected return result from {function_call_part.name} function call with args={function_call_part.args}, empty function call result")

                if verbose:
                    print(f"-> {function_call_part_result.parts[0].function_response.response}")
            
                function_response_parts_ls.append(function_call_part_result.parts[0])
            if not function_response_parts_ls:
                raise Exception("No function responses generated, exiting")    
            
            messages.append(
                types.Content(
                    role="user",
                    parts=function_response_parts_ls
                )
            )

            loop_limiter -= 1
    except Exception as e:
        return f"Error encountered during execution of generat_content() function call --> {e}"

def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)

    if (len(sys.argv) < 2):
        raise ValueError(f"Expected token content as input argument, received {sys.argv}")
    
    verbose = "--verbose" in sys.argv
    args = []
    for arg in sys.argv[1:]:
        if not arg.startswith("--"):
            args.append(arg)

    if not args:
        print("AI Code Assistant")
        print('\nUsage: python main.py "your prompt here" [--verbose]')
        print('Example: python main.py "How do I fix the calculator?"')
        sys.exit(1)

    user_prompt = " ".join(args)

    if verbose:
        print(f"User prompt: {user_prompt}")

    messages = [
        types.Content(role="user", parts=[types.Part(text=user_prompt)]),
    ]

    final_text = generate_content(client, messages, verbose)

    if final_text:
        print(final_text)
        
if __name__ == "__main__":
    main()