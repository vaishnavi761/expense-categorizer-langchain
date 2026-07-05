from pydantic import BaseModel,Field
class Expense(BaseModel):
    expense_cateogry:str=Field(
        description="category of the expense"
    )
    expense_type:str=Field(
        description="Essential or Non-Essential"
    )
    confidence_note:str=Field(
        description="Reason for the classification"
    )