import config
from openai import OpenAI

GROQ_URL = "https://api.groq.com/openai/v1"
MODELS = getattr(config,'GROQ_MODELS',["llama-3.1-8b-instant","mixtral-8x7b-32768"])

def generate_response(prompt:str,temperature:float=0.3,max_tokens:int=512)->str:
    key=getattr(config,"GROQ_API_KEY",None)
    if not key:
        return "Error: GROQ API KEY missing in the configga"
    c=OpenAI(api_key=key,base_url=GROQ_URL)
    last_error=None
    for m in MODELS:
        try:
            r=c.chat.completions.create(model=m
            messages=[{"role":"user","content":prompt}],
            temperature=temperature,
            max_tokens = max_tokens
            )
            return r.choices[0].messages.content
        except Exception as e:
            last_err = 0
        return (
            "Groq model failed."
            f"Tried models: {MODELS}"
            "FIX:"
            "1. switch to hf by import hf.py in main.py"
            "2. replace groq model in groq.py (GROQ_MODELS)."
            f"Details: {type(last_err).__name__}:{last_err}"

        )