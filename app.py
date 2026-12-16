```python
import os
import sqlite3
import pandas as pd
import gradio as gr

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "shopping_trends.db")



def get_connection():
    if not os.path.exists(DB_PATH):
        raise FileNotFoundError(
            "shopping_trends.db not found. "
            "Please upload the database to Hugging Face."
        )

    return sqlite3.connect(DB_PATH)


def get_summary_stats():

    with get_connection() as conn:

        query = """
        SELECT
            COUNT(*) AS Total_Transactions,
            ROUND(AVG(Purchase_Amount_USD), 2) AS Avg_Purchase,
            ROUND(AVG(Review_Rating), 2) AS Avg_Rating
        FROM shopping_trends
        """

        result = pd.read_sql_query(query, conn).iloc[0]

    return (
        f"🛍️ Total Transactions: {int(result['Total_Transactions'])} "
        f"| 💰 Average Purchase: ${result['Avg_Purchase']} "
        f"| ⭐ Average Rating: {result['Avg_Rating']}/5"
    )



def fetch_data_by_category(category):

    query = """
    SELECT
        Item_Purchased,
        Category,
        Purchase_Amount_USD,
        Size,
        Color,
        Season
    FROM shopping_trends
    WHERE Category = ?
    LIMIT 10
    """

    with get_connection() as conn:

        df = pd.read_sql_query(
            query,
            conn,
            params=(category,)
        )

    return df



with get_connection() as conn:

    categories = pd.read_sql_query(
        "SELECT DISTINCT Category FROM shopping_trends ORDER BY Category",
        conn
    )["Category"].dropna().tolist()



with gr.Blocks(title="Customer Shopping Trends Dashboard") as demo:

    gr.Markdown(
        """
        # 🛒 Customer Shopping Trends Dashboard

        ### Interactive Customer Shopping Analytics

        Explore customer shopping behaviour using SQLite database queries.
        """
    )


    gr.Markdown("## 📊 Database Global Metrics")

    stats_output = gr.Textbox(
        label="Shopping Statistics",
        value=get_summary_stats(),
        interactive=False
    )

  
    gr.Markdown("## 🔍 Select Category to Query")

    with gr.Row():

        category_input = gr.Dropdown(
            choices=categories,
            value=categories[0] if categories else None,
            label="Select Shopping Category"
        )

        query_btn = gr.Button(
            "Fetch From SQLite",
            variant="primary"
        )


    table_output = gr.DataFrame(
        label="SQLite Records Query Results"
    )

    query_btn.click(
        fn=fetch_data_by_category,
        inputs=category_input,
        outputs=table_output
    )


if __name__ == "__main__":

    demo.launch(
        server_name="0.0.0.0",
        server_port=7860
    )
```
