# AI Medical Advice Assistant
This project provides safe, over-the-counter medical advice using OpenAI's GPT models, with an added reflection step for safety and completeness review.

## Features
- Uses `gpt-3.5-turbo` to generate initial medical advice.
- Uses `gpt-4o` to reflect on and critique the advice for:
  - Side effects and allergy warnings
  - Recommendations to see a doctor for serious symptoms
  - Avoidance of definitive diagnoses
- Revises the advice if necessary based on the reflection.
- Outputs all stages: initial advice, critique, and revised advice.

## How It Works
1. **User Input:** User provides a medical question (e.g., "I have a sore throat and mild fever. What can I take?").
2. **Initial Advice:** GPT-3.5-Turbo generates advice in a fixed format.
3. **Reflection:** GPT-4o reviews the advice for medical safety.
4. **Revision:** If issues are found, GPT-4o rewrites the advice.
5. **Final Output:** The most accurate and safe advice is returned.

## Setup
1. Clone the repo:

    ```bash
    git clone https://github.com/manish-ch0pra/MedicalAdviceAgent-Reflection
    cd MedicalAdviceAgent-Reflection
    ```

2. Install dependencies:

    ```bash
    pip install -r requirements.txt
    ```

3. Replace your OpenAI API key in the script:
    ```python
    client = OpenAI(api_key="your-api-key-here")
    ```

## Usage
Run the script:

```python
python main.py
```

Example input:
I have a sore throat and mild fever. What can I take?

You'll see:
- Initial advice
- Safety critique
- Revised advice if needed
- Final output

## Disclaimer
This tool is for educational and prototyping purposes only. It is not a substitute for professional medical advice, diagnosis, or treatment.