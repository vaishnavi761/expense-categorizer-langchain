from langchain_core.output_parsers import PydanticOutputParser
from models import Expense
parser=PydanticOutputParser(
    pydantic_object=Expense
)