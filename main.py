import os
from dotenv import load_dotenv
from google import genai

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

def main():
    # Entrée en matière avant l'appel à répondre à la question
    print("Hello from heresta-ai!")
    # Vérification de la présence de la clé API qui doit se trouver dans le fichier .env
    if api_key is None:
        raise RuntimeError('no api key')
    # Appel de la réponse : model à spéficier et contents doit être le prompt
    response = client.models.generate_content(
    model='gemini-2.5-flash', contents='"Why is Boot.dev such a great place to learn backend development? Use one paragraph maximum."')
    # Vérification des métadonnées de la réponse récupérée dans la variable response
    if response.usage_metadata is None:
        raise RuntimeError("usage_metadata is None")
    # Appel du décompte des "tokens" utilisés par le prompt et sa réponse
    p_tokens = response.usage_metadata.prompt_token_count
    r_tokens = response.usage_metadata.candidates_token_count
    print(f"Prompt tokens: {p_tokens}")
    print(f"Response tokens: {r_tokens}")
    # Impression de la réponse
    print(response.text)


if __name__ == "__main__":
    main()
