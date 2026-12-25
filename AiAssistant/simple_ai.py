from google import genai
from dotenv import load_dotenv
from os import getenv
from tools import TOOLS,FUNCTION_MAP

load_dotenv()
api = getenv("GEMINI_API_KEY")

if not api:
    raise RuntimeError("GEMINI_API_KEY is not set")

client = genai.Client(api_key=api)

def get_response(prompt):
    response = client.interactions.create(
        model="gemini-3.5-flash-lite",
        system_instruction="You are a helpful funny assistant act chill and fun .",
        input=prompt,
        tools=TOOLS
    )
    print('response : ',response)
    for _ in response.steps:
        function_calls = [
            step for step in getattr(response, "steps", [])
            if getattr(step, "type", None) == "function_call"
        ]
        if not function_calls:
            break

        function_results = []
        for call in function_calls:
            function = FUNCTION_MAP.get(call.name)
            if function is None:
                result = f"Unknown function: {call.name}"
            else:
                result = function(**(call.arguments or {}))
            function_results.append({
                "type": "function_result",
                "call_id": call.id,
                "name": call.name,
                "result": result,
            })

        response = client.interactions.create(
            model="gemini-3.5-flash-lite",
            system_instruction="You are a helpful funny assistant act chill and fun .",
            previous_interaction_id=response.id,
            input=function_results,
            tools=TOOLS
        )

    return response.output_text

memory = []

def main():
    while True:
        user_input = input("enter prompt : ")
        if user_input.lower() in ['exit','bye','stop']:
            break
        memory.append({'user_instructions':user_input})
        prompt =""
        for item in memory:
            if 'user_instructions' in item:
                prompt += f"User: {item['user_instructions']}\n"
            elif 'model_response' in item:
                prompt += f"Assistant: {item['model_response']}\n"
        response = get_response(prompt)
        memory.append({'model_response':response})
        print(response)



if __name__ == "__main__":
    main()


    