import os
from dotenv import load_dotenv
from google import genai
import argparse
from google.genai import types
from prompts import system_prompt
from call_function import available_functions
from call_function import call_function
from functions.get_files_info import get_files_info

parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()

messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

if api_key == None:
    raise RuntimeError("Missing Gemini API key")

client = genai.Client(api_key=api_key)

def main():
    print("Hello from your-project-name!")

    if args.verbose:
        print(f"User prompt: {args.user_prompt}")

    iterations = range(20)

    for i in iterations:
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=messages,
            config=types.GenerateContentConfig(tools=[available_functions], system_instruction=system_prompt, temperature=0)
        )

        if len(response.candidates) > 0:
            for candidate in response.candidates:
                messages.append(candidate.content)

        if response.usage_metadata == None:
            raise RuntimeError("Response usage metadata is None, API call likely failed")

        if args.verbose:
            print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
            print(f"Response tokens: {response.usage_metadata.candidates_token_count}")

        if response.function_calls != None:
            function_results = []
            for function_call in response.function_calls:
                function_call_result = call_function(function_call)

                if len(function_call_result.parts) < 1:
                    raise Exception("Function call result parts list doesn't have any items on it")

                if function_call_result.parts[0].function_response is None:
                    raise Exception("Function call result function_response is somehow None")

                function_results.append(function_call_result.parts[0])

                if args.verbose:
                    print(f"-> {function_call_result.parts[0].function_response.response}")

            messages.append(types.Content(role="user", parts=function_results))
        else:
            print(response.text)
            return

        if i == iterations[-1]:
            print("Reached end of last iteration without a final response")
            exit(1)

if __name__ == "__main__":
    main()

