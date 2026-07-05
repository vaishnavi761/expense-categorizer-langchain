
    
from langchain_core.prompts import ChatPromptTemplate

from parser import parser


chat_prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
You are an expert expense categorizer.

Classify the user's expense.

{format_instructions}
"""
        ),

        (
            "human",
            "{expense}"
        )
    ]
).partial(
    format_instructions=parser.get_format_instructions()
)
