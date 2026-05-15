import os
import json
from dotenv import load_dotenv
from openai import OpenAI
from functions.search_web import search_web

# Load environment variables
load_dotenv()
api_key = os.environ.get('OPENROUTER_API_KEY')

if not api_key:
    print("Error: OPENROUTER_API_KEY environment variable is missing.")
    exit(1)

# Initialize OpenAI client with OpenRouter base URL
client = OpenAI(
    api_key=api_key,
    base_url="https://openrouter.ai/api/v1"
)

# Define available tools
tools = [
    {
        "type": "function",
        "function": {
            "name": "search_web",
            "description": "Search the web for information",
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {
                        "type": "string",
                        "description": "The query to search for"
                    }
                },
                "required": ["query"]
            }
        }
    }
]

available_tools = {
    "search_web": search_web
}

# System prompt to set the agent's behavior
messages = [
    {
        "role": "system",
        "content": (
            "You are a helpful and intelligent Research Agent. You have access to a tool "
            "that allows you to search the web. Use it to find up-to-date information "
            "when answering user questions. If you don't know the answer, use the search tool. "
            "Always cite your sources if possible."
        )
    }
]

def main():
    print("Welcome to the Research Agent! Type 'exit' or 'quit' to stop.")
    
    while True:
        user_input = input("\nYou: ")
        if user_input.lower() in ['exit', 'quit']:
            print("Goodbye!")
            break
            
        messages.append({"role": "user", "content": user_input})
        
        while True:
            # Call the LLM
            response = client.chat.completions.create(
                tools=tools,
                model="openrouter/free", # Or your preferred model
                messages=messages
            )
            
            response_message = response.choices[0].message
            
            # If the model doesn't want to call any tools, we can just print its response and break
            if not response_message.tool_calls:
                print(f"\nAgent: {response_message.content}")
                messages.append({"role": "assistant", "content": response_message.content})
                break
                
            # If the model wants to call tools, we append its message and handle the tool calls
            messages.append(response_message)
            
            for tool_call in response_message.tool_calls:
                function_name = tool_call.function.name
                function_to_call = available_tools.get(function_name)
                
                if function_to_call:
                    print(f"\n[Agent is using tool: {function_name}...]")
                    function_args = json.loads(tool_call.function.arguments)
                    
                    try:
                        # Call the function
                        function_response = function_to_call(**function_args)
                    except Exception as e:
                        function_response = f"Error calling function: {str(e)}"
                        
                    # Append the tool's response to the messages
                    messages.append({
                        "role": "tool",
                        "tool_call_id": tool_call.id,
                        "name": function_name,
                        "content": str(function_response)
                    })
                else:
                    messages.append({
                        "role": "tool",
                        "tool_call_id": tool_call.id,
                        "name": function_name,
                        "content": f"Error: Tool {function_name} not found."
                    })

if __name__ == "__main__":
    main()