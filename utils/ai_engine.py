import os
from openai import OpenAI
from dotenv import load_dotenv

# Load environment variables from the .env file
load_dotenv()

# Create OpenAI client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def analyze_security_input(user_input):
    """
    This function sends the user's security text to the AI model
    and asks it to analyze the alert like a cybersecurity analyst.
    """

    if not user_input or user_input.strip() == "":
        return "Please enter a security alert, CVE, IOC, or log to analyze."

    prompt = f"""
You are an AI Security Analyst Assistant.

Analyze the following cybersecurity input:

{user_input}

Return the answer in this exact structure:

1. Plain-English Summary:
Explain what this means in simple language.

2. Security Category:
Classify it as one of the following:
- Vulnerability
- Malware
- Phishing
- Suspicious Login
- Network Attack
- IOC
- Unknown

3. Severity:
Choose one:
- Low
- Medium
- High
- Critical

Explain why you chose that severity.

4. Possible Attack Scenario:
Explain how an attacker could use this in a real-world attack.

5. Recommended Actions:
Give clear defensive steps a security analyst should take.

6. MITRE ATT&CK Mapping:
Map the activity to likely MITRE ATT&CK tactics and techniques if possible.

7. Analyst Notes:
Give extra investigation tips, logs to check, or questions an analyst should ask.
"""

    try:
        response = client.responses.create(
            model="gpt-5.5",
            input=prompt
        )

        return response.output_text

    except Exception as e:
        return f"Error analyzing input: {str(e)}"