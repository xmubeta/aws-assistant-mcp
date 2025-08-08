import os
from strands.models.openai import OpenAIModel
from dotenv import load_dotenv

# Model configuration constants
DEFAULT_MODEL_PARAMS = {
    "max_tokens": 10000,
    "temperature": 0.7,
}

DEFAULT_MODEL_ID = "gpt-4"

def get_openai_model():
    """
    Create and return a configured OpenAI model instance.
    
    Returns:
        OpenAIModel: Configured OpenAI model instance
    """
    model_params = DEFAULT_MODEL_PARAMS
    load_dotenv()
    api_key = os.getenv("OPENAI_API_KEY")
    api_base = os.getenv("OPENAI_API_BASE")
    model = os.getenv("OPENAI_MODEL", DEFAULT_MODEL_ID)
    
    return OpenAIModel(
        client_args={"api_key": api_key, "base_url": api_base},
        model_id=model,
        params=DEFAULT_MODEL_PARAMS

    )


