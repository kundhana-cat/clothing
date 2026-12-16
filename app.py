```python
import os
import sqlite3
import pandas as pd
import gradio as gr

# --------------------------------------------------
# DATABASE CONFIGURATION
# --------------------------------------------------

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "shopping_trends.db")


def get_connection():
    if not os.path.exists(DB_PATH):
        raise FileNotFoundError(
            "shopping_trends.db not found. "
            "Please upload the database to your GitHub repository."
        )

    return sqlite3.connect(DB_PATH)


# --------------------------------------------------
# SUMMARY STATISTICS
# --------------------------------------------------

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


# --------------------------------------------------
# CATEGORY-BASED DATA QUERY
# --------------------------------------------------

def fetch_data_by_category(category):

    if not category:
        return pd.DataFrame()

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


# --------------------------------------------------
# LOAD CATEGORY OPTIONS
# --------------------------------------------------

with get_connection() as conn:

    categories = pd.read_sql_query(
        """
        SELECT DISTINCT Category
        FROM shopping_trends
        ORDER BY Category
        """,
        conn
    )["Category"].dropna().tolist()


# --------------------------------------------------
# GRADIO DASHBOARD INTERFACE
# --------------------------------------------------

with gr.Blocks(
    title="Customer Shopping Trends Dashboard",
    theme=gr.themes.Soft()
) as demo:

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

    gr.Mark
