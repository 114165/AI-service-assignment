import google.generativeai as genai

API_KEY = ""

genai.configure(api_key=API_KEY)

for model in genai.list_models():
    print(model.name)
    print(API_KEY[:8])