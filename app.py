import streamlit as st

from chains import chain

st.set_page_config(
    page_title="Expense Categorizer",
    page_icon="💰",
    layout="centered"
)

st.title("💰 Expense Categorizer")

st.write("Enter an expense description.")

expense = st.text_input(
    "Expense Description",
    placeholder="Example: Paid monthly electricity bill"
)

if st.button("Categorize"):

    if expense.strip() == "":
        st.warning("Please enter an expense description.")

    else:

        try:

            with st.spinner("Categorizing expense..."):

                result = chain.invoke(
                    {
                        "expense": expense
                    }
                )

            output = {
                "expense_category": result.expense_category,
                "expense_type": result.expense_type,
                "confidence_note": result.confidence_note
            }

            st.success("Expense Categorized Successfully")

            st.json(output)

        except Exception as e:

            st.error("Something went wrong while categorizing the expense.")

            st.exception(e)