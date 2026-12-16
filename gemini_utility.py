import os
import json
from google import genai

#https://aistudio.google.com/docs/get-started

working_directory = os.path.dirname(os.path.abspath(__file__))

config_file_path = f"{working_directory}/config.json"
with open(config_file_path) as f:
    config_data = json.load(f)

#loading the api key
GOOGLE_API_KEY = config_data["GOOGLE_API_KEY"]

#configuring genai with API key
client = genai.Client(api_key=GOOGLE_API_KEY)

#function for chatbot
def get_gemini_client():
    return client

#function for image captioning
def get_gemini_caption(prompt, image):
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=[prompt, image],
    )
    if not response.text:
        print(response.candidates, response.prompt_feedback)
    return response.text

#functions to get embeddings for text
def get_gemini_embeddings(input_text):
    result = client.models.embed_content(
        model="gemini-embedding-2",
        contents=f"task: search result | query: {input_text}",
    )
    embedding_list= result.embeddings[0].values
    return embedding_list

#function to get a response
def get_gemini_response(user_prompt):
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=user_prompt,
    )
    result = response.text
    return result