import streamlit as st
from datetime import date

from ai import is_ai_error
from backend import (
    chat_with_expensewise,
    create_expense,
    extract_receipt_fields,
    get_dashboard_data,
    load_chat_history,
)
from db import DatabaseError


st.set_page_config(page_title="ExpenseWise", page_icon="💰")
st.title("ExpenseWise – Know Where Your Money Goes")
st.caption("Track sample expenses, ask policy questions, and view monthly trends.")

page = st.sidebar.radio(
    "Choose a page",
    ["Chat", "Receipt & Expense", "Dashboard"],
)

if page == "Chat":
    st.subheader("ExpenseWise chat")
    st.caption("Use sample messages only. No real personal or financial data.")
    session_id = st.text_input(
        "Chat session",
        value="demo-session",
        help="Use the same session name to reload saved messages.",
    )
    user_message = st.text_input(
        "Your question or expense request",
        placeholder="Example: What is the sample expense limit?",
    )

if page == "Chat" and session_id.strip():
    try:
        history = load_chat_history(session_id)
        if history:
            st.caption("Saved conversation")
            for message in history:
                st.chat_message(message["role"]).write(message["content"])
        else:
            st.info("No saved messages yet. Send a sample question to start.")
    except DatabaseError:
        st.error("The database is unavailable. Please try again.")

if page == "Chat" and st.button("Send message", type="primary"):
    if not user_message.strip():
        st.warning("Please enter a message.")
    else:
        try:
            with st.spinner("ExpenseWise is thinking..."):
                reply = chat_with_expensewise(session_id, user_message)
        except (ValueError, DatabaseError) as error:
            st.error(str(error))
        else:
            if is_ai_error(reply):
                st.error(reply)
            else:
                st.chat_message("assistant").write(reply)

if page == "Receipt & Expense":
    st.subheader("Add a receipt expense")
    st.caption("Upload a public sample receipt, review the extracted fields, then save.")
    uploaded_receipt = st.file_uploader(
        "Choose a sample JPG or PNG receipt",
        type=["jpg", "jpeg", "png"],
    )

    if uploaded_receipt:
        signature = (uploaded_receipt.name, uploaded_receipt.size)
        if st.session_state.get("receipt_signature") != signature:
            with st.spinner("Reading the receipt..."):
                result = extract_receipt_fields(
                    uploaded_receipt.getvalue(),
                    uploaded_receipt.type,
                )
            if result["success"]:
                st.session_state["receipt_fields"] = result["fields"]
                st.session_state["receipt_signature"] = signature
                st.success("Receipt read. Check the fields before saving.")
            else:
                st.error(result["error"])

    fields = st.session_state.get(
        "receipt_fields",
        {
            "amount": 0.0,
            "category": "",
            "description": "",
            "expense_date": date.today().isoformat(),
            "source": "receipt",
        },
    )

    with st.form("receipt_form"):
        amount_value = max(0.01, float(fields["amount"]))
        amount = st.number_input(
            "Amount",
            min_value=0.01,
            value=amount_value,
        )
        category = st.text_input(
            "Category",
            value=fields["category"],
            placeholder="Example: Travel",
        )
        description = st.text_input(
            "Description",
            value=fields["description"],
            placeholder="Example: Sample bus fare",
        )
        expense_date = st.date_input(
            "Expense date",
            value=date.fromisoformat(fields["expense_date"]),
        )
        save = st.form_submit_button("Confirm and save expense", type="primary")

    if save:
        result = create_expense(
            amount,
            category,
            description,
            expense_date.isoformat(),
            "receipt",
        )
        if result["success"]:
            st.success(f"Expense saved with ID {result['expense_id']}.")
        else:
            st.error(result["error"])

if page == "Dashboard":
    st.subheader("Monthly dashboard")
    st.caption("Totals are calculated from saved sample expenses.")
    selected_month = st.text_input(
        "Month (YYYY-MM)",
        value=date.today().strftime("%Y-%m"),
    )
    try:
        summary = get_dashboard_data(selected_month)
    except (ValueError, DatabaseError) as error:
        st.error(str(error))
    else:
        st.metric("Monthly total", f"{summary['total']:.2f}")
        if summary["categories"]:
            st.caption("Totals by category")
            st.table(summary["categories"])
            chart_data = summary["categories"]
            bar_chart, pie_chart = st.columns(2)
            with bar_chart:
                st.caption("Bar graph")
                st.vega_lite_chart(
                    chart_data,
                    {
                        "mark": {
                            "type": "bar",
                            "cornerRadiusTopLeft": 6,
                            "cornerRadiusTopRight": 6,
                        },
                        "encoding": {
                            "x": {
                                "field": "category",
                                "type": "nominal",
                                "title": "Category",
                                "axis": {"labelAngle": -45},
                            },
                            "y": {
                                "field": "total",
                                "type": "quantitative",
                                "title": "Total",
                            },
                            "color": {
                                "field": "category",
                                "type": "nominal",
                                "scale": {"scheme": "tableau10"},
                                "legend": None,
                            },
                            "tooltip": [
                                {"field": "category", "type": "nominal"},
                                {"field": "total", "type": "quantitative"},
                            ],
                        },
                    },
                    use_container_width=True,
                )
            with pie_chart:
                st.caption("Pie chart")
                st.vega_lite_chart(
                    chart_data,
                    {
                        "mark": {"type": "arc", "innerRadius": 45},
                        "encoding": {
                            "theta": {"field": "total", "type": "quantitative"},
                            "color": {
                                "field": "category",
                                "type": "nominal",
                                "scale": {"scheme": "tableau10"},
                            },
                            "tooltip": [
                                {"field": "category", "type": "nominal"},
                                {"field": "total", "type": "quantitative"},
                            ],
                        },
                    },
                    use_container_width=True,
                )
        else:
            st.info("No expenses were recorded for this month.")
