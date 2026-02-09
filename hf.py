import config
from huggingface_hub import InferenceClient

MODELS = getattr(config,"HF_MODEL",["meta-llama/Llama-3.1-8B-Intruct"])

def generate_response(prompt:str,temperature:float=0.2,max_tokens:int=512)->str:
    key = getattr(config,"HF_API_KEY")
    if not key:
        return "Error: HF_API_KEY missing config.py"
    
    last_err=None
    for m in MODELS:
        try:
            c=InferenceClient(model=m,token=key)
            r=c.chat_completion(
                messages=[{"role":"user","content":prompt}],
                temperature=temperature,
                max_tokens = max_tokens
            )
            return r.choices[0].message.content
        except Exception as e:
            last_err = e
    return (
        "Hugging Face model failed"
        f"Tried models: {MODELS}"
        "Fix:"
        "1. switch to groq by importing groq.py in main.py"
        "2. replace HF model in hf.py (HF_MODEL)."
        f"Details{type(last_err).__name__}: {last_err}"
    )