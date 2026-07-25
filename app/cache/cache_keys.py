import hashlib
def normalize_prompt(prompt: str) -> str:
    return " ".join(prompt.strip().lower().split())

def llm_prompt_key(prompt: str) -> str:
     """
    Generate Redis cache key for LLM prompt.
    """
     normalized_prompt =normalize_prompt(prompt)
     prompt_hash=hashlib.sha256(normalized_prompt.encode()).hexdigest()
     return f"llm:{prompt_hash}"