# 🛍️ Customer Shopping Trends Dashboard

An interactive data analytics dashboard built using Python, Gradio, Pandas, and SQLite to explore customer shopping behaviour and analyze shopping trends.

## 📌 Project Overview

The Customer Shopping Trends Dashboard helps users understand customer purchasing patterns through an interactive interface.

It connects to an SQLite database to display shopping statistics and retrieve product information based on selected categories.

The dashboard makes shopping data easier to explore and understand.

## 🎯 Objectives

- Analyze customer shopping behaviour.
- Display important shopping statistics.
- Explore shopping records category-wise.
- Connect Python applications with SQLite databases.
- Present data through an interactive dashboard.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Gradio | Interactive dashboard interface |
| Pandas | Data manipulation and analysis |
| NumPy | Numerical operations |
| Plotly | Data visualization support |
| SQLite | Database management |

## ✨ Features

- **Total Transactions:** Displays the total number of shopping transactions.
- **Average Purchase:** Calculates the average purchase amount.
- **Average Rating:** Shows the average customer review rating.
- **Category Selection:** Allows users to select different shopping categories.
- **Database Integration:** Fetches shopping records directly from SQLite.
- **Interactive Dashboard:** Provides a simple and user-friendly interface.

## 📂 Project Structure

```text
clothing/
│
├── app.py
├── requirements.txt
├── shopping_trends.db
└── shopping_trends_updated.csv
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/kundhana-cat/clothing.git
```

### 2. Navigate to the Project Folder

```bash
cd clothing
```

### 3. Install Required Libraries

```bash
pip install -r requirements.txt
```

### 4. Run the Application

```bash
python app.py
```

### 5. Open the Dashboard

Open the local URL displayed in your terminal (usually):

```text
http://127.0.0.1:7860
```

## 📊 Dataset

The project uses customer shopping trends data containing information about:

- Items Purchased
- Product Categories
- Purchase Amount
- Product Size
- Product Color
- Shopping Season
- Customer Review Ratings

The dataset is stored in CSV format, while the SQLite database is used to retrieve and analyze shopping records.

## 🔄 Workflow

1. Load the shopping trends database.
2. Connect Python to the SQLite database.
3. Calculate overall shopping statistics.
4. Retrieve available product categories.
5. Allow users to select a category.
6. Fetch and display relevant shopping records.
7. Present the results through the Gradio dashboard.

## 🚀 Future Enhancements

- Add interactive charts and graphs.
- Include advanced customer behaviour analysis.
- Add filters for seasons, sizes, and colours.
- Implement customer segmentation.
- Provide more detailed shopping insights.

## 👩‍💻 Author

**Kundhana**

GitHub: [@kundhana-cat](https://github.com/kundhana-cat)

---

⭐ If you find this project useful, consider giving the repository a star!
