# 📱 Android App Market Analysis Dashboard

This project is a data analysis dashboard built with Streamlit to analyze Google Play Store apps, their ratings, installs, pricing, and user sentiment.

## Features

- **Data Overview:** View total apps, categories, free vs paid apps, missing values, and statistical summaries.
- **Market Analysis:** Visualizations of top categories, app rating distribution, most installed categories, and price distributions.
- **Sentiment Analysis:** Analysis of user reviews, sentiment distribution, polarity, and subjectivity.
- **Insights:** Key findings and business recommendations based on the data.

## Technologies Used

- Python
- Streamlit
- Pandas & NumPy
- Plotly
- Matplotlib & Seaborn

## Setup Instructions

1. Clone the repository.
2. Ensure you have the `datasets` folder containing `apps.csv` and `user_reviews.csv`.
3. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run the Streamlit application:
   ```bash
   streamlit run app.py
   ```
