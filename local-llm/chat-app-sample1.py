# ## 🤖 Method 2: Using `Ollama` (The Easiest Way to Start)

# If you want to run various models (Llama 3, Mistral, etc.) with minimal setup and management, use Ollama. It runs
# a background server that your Python script interacts with via an API call.

# ### 1. Setup (External)

# 1. **Install Ollama:** Download and install the Ollama application for your OS (macOS, Windows, Linux).
# 2. **Pull a model:** In your terminal, run:
#    ```bash
#    ollama run llama3
#    # This downloads and makes the model available
#    ```

# ### 2. Python Code

# ```python
import requests
import json

# The default local API URL for Ollama
OLLAMA_API_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "llama3" # Must be a model you have pulled with `ollama run [model]`

def generate_response_ollama(prompt: str, model: str):
    """Sends a request to the local Ollama API to generate text."""

    data = {
        "model": model,
        "prompt": prompt,
        "options": {
            "temperature": 0.7,
            "num_predict": 512  # Equivalent to max_tokens
        }
    }

    print(f"🚀 Requesting response from {model}...")

    try:
        response = requests.post(OLLAMA_API_URL, json=data)
        response.raise_for_status() # Raises an HTTPError for bad status codes

        # Ollama wraps the response in JSON format
        result = response.json()
        return result.get("response", "").strip()

    except requests.exceptions.ConnectionError:
        print("\n❌ ERROR: Could not connect to Ollama.")
        print("Please ensure Ollama is running in the background and the model has been pulled.")
        return None
    except Exception as e:
        print(f"\n❌ An unexpected error occurred: {e}")
        return None

# --- Main Execution ---
if __name__ == "__main__":

    prompt = "Explain the key differences between supervised and unsupervised learning."

    response = generate_response_ollama(prompt, MODEL_NAME)

    if response:
        print("\n=============================================")
        print(f"✨ Model Response ({MODEL_NAME}):")
        print(response)
        print("=============================================")