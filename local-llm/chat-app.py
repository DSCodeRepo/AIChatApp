# ## 🚀 Method 1: Using `llama-cpp-python` (Recommended for Performance)

# This is the best way to run quantized GGUF models efficiently on consumer hardware, as it utilizes optimized C++
# bindings.

# ### 1. Setup

# You need to install the library. **Note:** Installation can sometimes be complex depending on your hardware (CPU,
# CUDA/GPU).

# ```bash
# Standard installation (might default to CPU)
# pip install llama-cpp-python

# If you have CUDA and want GPU acceleration (highly recommended)
# You might need to follow specific instructions on the library's documentation,
# but generally, you'd install with flags like:
# pip install llama-cpp-python[cuda]


### 2. Python Code

# You must first download a GGUF model file (e.g., `mistral-7b-instruct-v0.2.Q4_K_M.gguf`) and place it in the same
# directory as your script.


from llama_cpp import Llama
import os

# --- Configuration ---
# Path to your downloaded GGUF model file
MODEL_PATH = "./path/to/your/model.gguf"
# Maximum context length the model can handle
N_CTX = 2048

# Check if the model file exists
if not os.path.exists(MODEL_PATH):
    print(f"⚠️ Error: Model not found at {MODEL_PATH}. Please download a GGUF model.")
    exit()

print("🚀 Initializing Llama model...")

try:
    # Initialize the LLM.
    # n_gpu_layers=-1 tells it to offload all possible layers to the GPU (if available).
    llm = Llama(
        model_path=MODEL_PATH,
        n_ctx=N_CTX,
        n_gpu_layers=-1,
        verbose=True # Shows which layers are loaded
    )
    print("✅ Model loaded successfully.")

    # --- Prompting ---
    prompt = "Explain the concept of quantum entanglement in simple terms."

    print("\n\n=============================================")
    print(f"🤖 Sending prompt: '{prompt}'")
    print("---------------------------------------------=")

    # Passing the prompt and generating the response
    output = llm(
        prompt,
        max_tokens=512,     # Max tokens to generate
        temperature=0.7,    # Creativity (0.0 is deterministic, 1.0 is creative)
        echo=False          # Don't repeat the prompt in the output
    )

    # The result is a dictionary
    generated_text = output["choices"][0]["text"]

    print("\n✨ Model Response:")
    print(generated_text.strip())

except Exception as e:
    print(f"\n❌ An error occurred: {e}")