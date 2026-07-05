# 💰 Expense Categorizer using LangChain

## Project Overview

This project classifies short expense descriptions into structured categories using LangChain and Google's Gemini model.

Example

Input

Paid monthly electricity bill

Output

```json
{
    "expense_category": "Utilities",
    "expense_type": "Essential",
    "confidence_note": "High confidence because the description clearly indicates a utility payment."
}
```

## Features

- LangChain LCEL
- ChatPromptTemplate
- Gemini LLM
- PydanticOutputParser
- Structured JSON Output
- Streamlit UI
- Error Handling

## Tech Stack

- Python
- LangChain
- Gemini
- Streamlit
- Pydantic

## Folder Structure

```
Expense_Categorizer/
│
├── app.py
├── chains.py
├── prompts.py
├── parser.py
├── models.py
├── requirements.txt
├── README.md
├── .gitignore
├── .env
```

## Installation

```bash
pip install -r requirements.txt
```

Run

```bash
streamlit run app.py
```