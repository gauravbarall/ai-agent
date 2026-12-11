import os
from dotenv import load_dotenv
from openai import OpenAI
import argparse
from prompts import system_prompt
from call_function import available_functions
import json
from call_function import call_function

def generate_content(client, messages):
    response = client.chat.completions.create(
        model="openrouter/free",
        messages=messages,
        tools = available_functions,
    )
    return response

def main():

    load_dotenv()
    api_key = os.environ.get("OPENROUTER_API_KEY")


    client = OpenAI(
        base_url = "https://openrouter.ai/api/v1",
        api_key = api_key
    )

    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")

    args = parser.parse_args()
    # Now we can access `args.user_prompt`

    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": args.user_prompt},
    ]

    # Initialize token counters
    total_prompt_tokens = 0
    total_completion_tokens = 0
    total_tokens = 0

    max_iterations_reached = False

    # Agent loop
    for _ in range(20):
        response = generate_content(client, messages)

        # Accumulate token usage
        usage = response.usage

        if usage is not None:
            total_prompt_tokens += usage.prompt_tokens or 0
            total_completion_tokens += usage.completion_tokens or 0
            total_tokens += usage.total_tokens or 0

        message = response.choices[0].message

        # append the assistant's message
        messages.append(message)
    
        if message.tool_calls:
            for tool_call in message.tool_calls:
                result_message = call_function(tool_call, verbose = args.verbose)

                if not result_message['content']:
                    raise Exception("Function call returned empty content")

                if args.verbose:
                    print(f"-> {result_message['content']}")

                # append the tool message from tool call
                messages.append(result_message)
        else:
            print(f"Final Response:\n{message.content}")
            break
    else:
        max_iterations_reached = True
        print("Error: Agent stopped after reaching the maximum number of iterations.")
    
    # Print accumulated token usage
    print("\nToken Usage:")
    print(f"Prompt tokens: {total_prompt_tokens}")
    print(f"Completion tokens: {total_completion_tokens}")
    print(f"Total tokens: {total_tokens}")

    if max_iterations_reached:
        raise SystemExit(1)
    

if __name__ == "__main__":
    main()
