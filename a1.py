import os 
import time
from google import genai
from google.genai import types
import config   # your config.py should contain: API_KEY = "your_key_here"


# --------------------------------------------------
# 2.Function: Generate a normal response
# --------------------------------------------------
def generate_response(prompt, temperature=0.5):
    """
    Generates a response from Gemini using the given prompt and temperature.
    """ 
    client = genai.Client(api_key=config.API_KEY)

    response = client.models.generate_content(
        model="gemini-1.5-flash",
        contents=prompt,
        config=types.GenerateContentConfig(
            temperature=temperature,
        )
    )

    return response.text


# --------------------------------------------------
# 3. Function: Main Tutorial Activity
# --------------------------------------------------
def temperature_prompt_activity():

    print("=" * 80)
    print("ADVANCED PROMPT ENGINEERING: TEMPERATURE & INSTRUCTION-BASED PROMPTS")
    print("=" * 80)

    print("\nIn this tutorial, we'll explore:")
    print("1. How temperature affects creativity")
    print("2. How instruction-based prompts guide AI output")
    print("\nLet's get started!\n")

     # ---------------- PART 1 ----------------
    print("\n" + "-" * 40)
    print("PART 1: TEMPERATURE EXPLORATION")
    print("-" * 40)

    user_prompt = input("\nEnter a creative prompt: ")

    temperatures = {
        "Low (0.2)": 0.2,
        "Medium (0.5)": 0.5,
        "High (0.8)": 0.8
    } 

    for label, temp in temperatures.items():
        print(f"\n--- {label} Temperature ---")
        result = generate_response(user_prompt, temp)
        print(result)
        time.sleep(1)

    # ---------------- PART 2 ----------------
    print("\n" + "-" * 40)
    print("PART 2: INSTRUCTION-BASED PROMPTS")
    print("-" * 40)


    topic = input("\nEnter a topic (e.g., climate change, AI, space): ")
    
    instruction_prompts = [
        f"Explain {topic} in simple terms for a beginner.",
        f"Write a persuasive paragraph about {topic}.",
        f"List 5 advantages and disadvantages of {topic}.",
        f"Explain {topic} as if you are a school teacher."


