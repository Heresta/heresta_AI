import os, argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt
from call_function import available_functions

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

def main():
    # Entrée en matière avant l'appel à répondre à la question
    print("Hello from heresta-ai!")
    # Ajout de la récupération d'un argument pour faire le prompt en dehors du code (uv run main.py "prompt")
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    # Vérification de la présence de la clé API qui doit se trouver dans le fichier .env
    if api_key is None:
        raise RuntimeError('no api key')
    # Ajout pour assurer la "conversation" avec l'IA
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
    # Appel de la réponse : model à spéficier, contents doit être le prompt, config est le style que l'on donne au prompt de réponse
    response = client.models.generate_content(model='gemini-2.5-flash', contents=messages, config=types.GenerateContentConfig(tools=[available_functions], system_instruction=system_prompt, temperature=0),)
    # Vérification des métadonnées de la réponse récupérée dans la variable response
    if response.usage_metadata is None:
        raise RuntimeError("usage_metadata is None")
    # Appel du décompte des "tokens" utilisés par le prompt et sa réponse
    p_tokens = response.usage_metadata.prompt_token_count
    r_tokens = response.usage_metadata.candidates_token_count
    # Limitation des informations sur le prompt si elles n'ont pas été demandées lors de l'appel du programme
    if args.verbose is True:
        print(f"User prompt: {args.user_prompt}")
        print(f"Prompt tokens: {p_tokens}")
        print(f"Response tokens: {r_tokens}")
    # Vérification de l'appel d'une fonction dans la réponse + Impression de la réponse
    if response.function_calls is None:
        print(response.text)
    else:
        for function_call in response.function_calls:
            print(f"Calling function: {function_call.name}({function_call.args})")


if __name__ == "__main__":
    main()
