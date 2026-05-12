import os
import argparse

from dotenv import load_dotenv
from google import genai
from google.genai import types

from prompts import system_prompt

from call_function import (
    available_functions,
    call_function
)

load_dotenv()

api_key = os.environ.get("GEMINI_API_KEY")

if api_key is None:
    raise RuntimeError("GEMINI_API_KEY not found")


# -----------------------------------
# ARGUMENTS
# -----------------------------------

parser = argparse.ArgumentParser(
    description="AI Agent"
)

parser.add_argument(
    "user_prompt",
    type=str
)

parser.add_argument(
    "--verbose",
    action="store_true"
)

args = parser.parse_args()


# -----------------------------------
# INITIAL MESSAGE HISTORY
# -----------------------------------

messages = [
    types.Content(
        role="user",

        parts=[
            types.Part(
                text=args.user_prompt
            )
        ]
    )
]


# -----------------------------------
# GEMINI CLIENT
# -----------------------------------

client = genai.Client(
    api_key=api_key
)


# -----------------------------------
# MAIN
# -----------------------------------

def main():

    # MAX 20 ITERATIONS

    for _ in range(20):


        # -----------------------------------
        # CALL GEMINI
        # -----------------------------------

        response = client.models.generate_content(

            model="gemini-2.5-flash",

            contents=messages,

            config=types.GenerateContentConfig(

                system_instruction=system_prompt,

                tools=[available_functions],

                temperature=0
            ),
        )


        # -----------------------------------
        # VERBOSE INFO
        # -----------------------------------

        if args.verbose:

            print(
                f"Prompt tokens: "
                f"{response.usage_metadata.prompt_token_count}"
            )

            print(
                f"Response tokens: "
                f"{response.usage_metadata.candidates_token_count}"
            )


        # -----------------------------------
        # SAVE MODEL RESPONSES
        # -----------------------------------

        if response.candidates:

            for candidate in response.candidates:

                messages.append(candidate.content)


        # -----------------------------------
        # IF MODEL WANTS FUNCTIONS
        # -----------------------------------

        if response.function_calls:

            function_responses = []


            for function_call in response.function_calls:


                # EXECUTE FUNCTION

                function_call_result = call_function(

                    function_call,

                    verbose=args.verbose
                )


                # SAFETY CHECKS

                if not function_call_result.parts:

                    raise Exception(
                        "No parts in function result"
                    )


                if not function_call_result.parts[0].function_response:

                    raise Exception(
                        "No function response"
                    )


                if not function_call_result.parts[0].function_response.response:

                    raise Exception(
                        "No response returned"
                    )


                # SAVE TOOL RESULT

                function_responses.append(
                    function_call_result.parts[0]
                )


                # VERBOSE OUTPUT

                if args.verbose:

                    print(
                        "-> "
                        f"{function_call_result.parts[0].function_response.response}"
                    )


            # -----------------------------------
            # GIVE TOOL RESULTS BACK TO GEMINI
            # -----------------------------------

            messages.append(

                types.Content(
                    role="user",

                    parts=function_responses
                )
            )


        # -----------------------------------
        # FINAL RESPONSE
        # -----------------------------------

        else:

            print("\nFinal response:\n")

            print(response.text)

            return


    # -----------------------------------
    # LOOP LIMIT REACHED
    # -----------------------------------

    print(
        "Agent stopped after 20 iterations."
    )


if __name__ == "__main__":
    main()
