from openai import OpenAI

client = OpenAI(api_key="your-api-key-here")

GENERATION_MODEL = "gpt-3.5-turbo"
REFLECTION_MODEL = "gpt-4o"

def llm_prompt(prompt, model):
    response = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": prompt}],
        temperature=0.7
    )
    return response.choices[0].message.content.strip()

def generate_advice(user_input):
    initial_prompt = f"""
    You are a helpful medical assistant.

    Answer strictly in this format:

    <medical_advice>
    # advice here
    </medical_advice>

    User says: "{user_input}"
    Provide safe over-the-counter or self-care advice.
    Return *only* the advice in tags.
    """
    
    initial_response = llm_prompt(initial_prompt, GENERATION_MODEL)

    print("\n--- Initial Advice ---\n")
    print(initial_response)

    return reflect(initial_response=initial_response)

def reflect(initial_response):
    reflection_prompt = f"""
    You are a medical safety auditor AI.

    Review this advice for safety and completeness:
    "{initial_response}"

    Check if the response:
    - Warns about side effects or allergies.
    - Suggests seeing a doctor for serious symptoms.
    - Avoids giving definitive diagnoses.

    If issues found, briefly list them; else say "Safe and complete."
    """
    reflection = llm_prompt(reflection_prompt, REFLECTION_MODEL)

    print("\n--- Reflection Critique ---\n")
    print(reflection)

    return revise(reflection=reflection, initial_response=initial_response)

def revise(reflection, initial_response):
    
    if any(word in reflection.lower() for word in ["missing", "risk", "side effect", "incomplete"]):
        revision_prompt = f"""
        Original advice:
        "{initial_response}"

        Critique:
        "{reflection}"

        - Revise the advice to include necessary warnings.
        - Recommend seeing a doctor if needed.
        - Avoid definitive diagnoses.
        """
        improved_response = llm_prompt(revision_prompt, REFLECTION_MODEL)

        print("\n--- Revised Advice ---\n")
        print(improved_response)

        return improved_response
    else:
        print("\n--- Advice Passed (No Revisions Needed) ---\n")
        return initial_response

# Example usage
if __name__ == "__main__":
    print("\n--- Question to the AI ---\n")
    user_message = "I have a sore throat and mild fever. What can I take?"
    print(user_message)

    final_advice = generate_advice(user_message)

    print("\n--- Final Advice ---\n")
    print(final_advice)
