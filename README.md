# AI Security Analyst Assistant

An AI-powered cybersecurity assistant that analyzes security alerts, CVEs, IOCs, suspicious logs, and threat activity using a Flask web application and OpenAI API integration.

## Features

- Analyze suspicious login activity
- Explain CVEs in plain English
- Review suspicious commands and logs
- Provide severity ratings
- Recommend defensive actions
- Map activity to MITRE ATT&CK concepts
- Generate analyst-style investigation notes

## Tech Stack

- Python
- Flask
- HTML
- CSS
- OpenAI API
- python-dotenv

## Project Purpose

This project simulates how a SOC analyst assistant could help security teams investigate alerts faster by translating raw security data into clear explanations, risk ratings, and recommended response steps.

## How to Run

```bash
pip3 install -r requirements.txt
python3 app.py
