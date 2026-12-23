from google import genai
from dotenv import load_dotenv
from os import getenv

load_dotenv()
api = getenv("GEMINI_API_KEY")

if not api:
    raise RuntimeError("GEMINI_API_KEY is not set")

client = genai.Client(api_key=api)

def get_response(prompt):
    response = client.interactions.create(
        model="gemini-helium",
        system_instruction="You are a helpful funny assistant act chill and fun .",
        input=prompt,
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


    