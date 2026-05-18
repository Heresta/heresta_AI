import os, argparse, sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt
from call_function import available_functions, call_function


def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)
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
    for n in range(20):
        # Appel de la réponse : model à spéficier, contents doit être le prompt, config est le style que l'on donne au prompt de réponse
        response = client.models.generate_content(model='gemini-2.5-flash', contents=messages, config=types.GenerateContentConfig(tools=[available_functions], system_instruction=system_prompt, temperature=0),)
        if response.candidates:
            for candidate in response.candidates:
                messages.append(candidate.content)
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
        function_responses = []
        if response.function_calls is None:
            return print(response.text)
        else:
            for function_called in response.function_calls:
                # print(f"Calling function: {function_called.name}({function_called.args})")
                function_call_result = call_function(function_called, verbose=True)
                if not function_call_result.parts:
                    raise Exception("It has no parts in the result (empty list).")

                function_response = function_call_result.parts[0].function_response

                if function_response is None:
                    raise Exception("It is not a FunctioResponse object.")

                if function_response.response is None:
                    raise Exception("There is no response.")
                
                function_responses.append(function_call_result.parts[0])

                if args.verbose == True:
                    print(f"-> {function_call_result.parts[0].function_response.response}")
            messages.append(types.Content(role="user", parts=function_responses))
            if n == 20:
                print("The number of interactions is limited to 20. You've reached 20 interactions.")
                sys.exit("Code 1")



if __name__ == "__main__":
    main()
