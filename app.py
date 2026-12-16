import os
import sqlite3
import pandas as pd
import gradio as gr

# ==========================================
# DATABASE CONFIGURATION
# ==========================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "shopping_trends.db")


# ==========================================
# DATABASE CONNECTION
# ==========================================

def get_connection():
    if not os.path.exists(DB_PATH):
        raise FileNotFoundError(
            "shopping_trends.db not found. "
            "Please upload shopping_trends.db to GitHub."
        )

    return sqlite3.connect(DB_PATH)


# ==========================================
# SUMMARY STATISTICS
# ==========================================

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

    total = int(result["Total_Transactions"])
    average_purchase = result["Avg_Purchase"]
    average_rating = result["Avg_Rating"]

    return (
        f"🛍️ Total Transactions: {total} "
        f"| 💰 Average Purchase: ${average_purchase} "
        f"| ⭐ Average Rating: {average_rating}/5"
    )


# ==========================================
# FETCH CATEGORY DATA
# ==========================================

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


# ==========================================
# LOAD CATEGORIES
# ==========================================

with get_connection() as conn:

    categories = pd.read_sql_query(
        """
        SELECT DISTINCT Category
        FROM shopping_trends
        ORDER BY Category
        """,
        conn
    )["Category"].dropna().tolist()


# ==========================================
# GRADIO DASHBOARD
# ==========================================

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


# ==========================================
# RENDER DEPLOYMENT
# ==========================================

if __name__ == "__main__":

    port = int(os.environ.get("PORT", 7860))

    demo.launch(
        server_name="0.0.0.0",
        server_port=port
    )
