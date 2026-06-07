import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import matplotlib.pyplot as plt
import seaborn as sns

# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="Android App Market Analysis",
    page_icon="📱",
    layout="wide"
)

st.title("📱 Android App Market Analysis Dashboard")
st.markdown(
    "Analyze Google Play Store apps, ratings, installs, pricing, and user sentiment."
)

# =====================================================
# LOAD DATA
# =====================================================

@st.cache_data
def load_apps():
    return pd.read_csv("datasets/apps.csv")

@st.cache_data
def load_reviews():
    return pd.read_csv("datasets/user_reviews.csv")

try:
    apps = load_apps()
    reviews = load_reviews()
except Exception as e:
    st.error(f"Dataset Error: {e}")
    st.stop()

# =====================================================
# DATA CLEANING
# =====================================================

apps = apps.drop_duplicates()

apps["Rating"] = pd.to_numeric(
    apps["Rating"],
    errors="coerce"
)

apps["Reviews"] = pd.to_numeric(
    apps["Reviews"],
    errors="coerce"
)

apps["Installs"] = (
    apps["Installs"]
    .astype(str)
    .str.replace("+", "", regex=False)
    .str.replace(",", "", regex=False)
)

apps["Installs"] = pd.to_numeric(
    apps["Installs"],
    errors="coerce"
)

apps["Price"] = (
    apps["Price"]
    .astype(str)
    .str.replace("$", "", regex=False)
)

apps["Price"] = pd.to_numeric(
    apps["Price"],
    errors="coerce"
)

reviews["Sentiment"] = reviews["Sentiment"].fillna("Unknown")

# =====================================================
# TABS
# =====================================================

tab1, tab2, tab3, tab4 = st.tabs([
    "📊 Data Overview",
    "📈 Market Analysis",
    "💬 Sentiment Analysis",
    "📌 Insights"
])

# =====================================================
# TAB 1
# =====================================================

with tab1:

    st.subheader("Dataset Overview")

    total_apps = apps["App"].nunique()
    total_categories = apps["Category"].nunique()

    free_apps = len(apps[apps["Type"] == "Free"])
    paid_apps = len(apps[apps["Type"] == "Paid"])

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Apps", f"{total_apps:,}")
    col2.metric("Categories", total_categories)
    col3.metric("Free Apps", f"{free_apps:,}")
    col4.metric("Paid Apps", f"{paid_apps:,}")

    st.subheader("Apps Dataset Preview")
    st.dataframe(apps.head())

    st.subheader("Missing Values")

    missing = apps.isnull().sum().reset_index()
    missing.columns = ["Column", "Missing Values"]

    st.dataframe(missing)

    st.subheader("Statistical Summary")
    st.dataframe(apps.describe())

# =====================================================
# TAB 2
# =====================================================

with tab2:

    category_count = (
        apps["Category"]
        .value_counts()
        .head(15)
        .reset_index()
    )
    category_count.columns = ["Category", "Apps"]

    fig1 = px.bar(
        category_count,
        x="Category",
        y="Apps",
        title="Top Categories by Number of Apps",
        height=400
    )

    fig2 = px.histogram(
        apps,
        x="Rating",
        nbins=30,
        title="App Rating Distribution",
        height=400
    )

    install_data = (
        apps.groupby("Category")["Installs"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
        .reset_index()
    )

    fig3 = px.bar(
        install_data,
        x="Category",
        y="Installs",
        title="Most Installed Categories",
        height=400
    )

    fig4 = px.pie(
        apps,
        names="Type",
        title="Free vs Paid Apps",
        height=400
    )

    paid = apps[apps["Price"] > 0]

    fig5 = px.histogram(
        paid,
        x="Price",
        nbins=30,
        title="Paid App Price Distribution",
        height=400
    )

    col1, col2 = st.columns(2)
    
    with col1:
        st.plotly_chart(fig1, use_container_width=True)
        st.plotly_chart(fig3, use_container_width=True)
        st.plotly_chart(fig5, use_container_width=True)

    with col2:
        st.plotly_chart(fig2, use_container_width=True)
        st.plotly_chart(fig4, use_container_width=True)

# =====================================================
# TAB 3
# =====================================================

with tab3:

    sentiment_count = (
        reviews["Sentiment"]
        .value_counts()
        .reset_index()
    )
    sentiment_count.columns = ["Sentiment", "Count"]

    fig6 = px.pie(
        sentiment_count,
        names="Sentiment",
        values="Count",
        title="Sentiment Distribution",
        height=400
    )

    fig7 = px.histogram(
        reviews,
        x="Sentiment_Polarity",
        nbins=40,
        title="Sentiment Polarity",
        height=400
    )

    fig8 = px.histogram(
        reviews,
        x="Sentiment_Subjectivity",
        nbins=40,
        title="Sentiment Subjectivity",
        height=400
    )

    col1, col2 = st.columns(2)
    with col1:
        st.plotly_chart(fig6, use_container_width=True)
    with col2:
        st.plotly_chart(fig7, use_container_width=True)

    st.plotly_chart(fig8, use_container_width=True)

    st.subheader("Sample Reviews")
    st.dataframe(
        reviews[
            [
                "App",
                "Translated_Review",
                "Sentiment"
            ]
        ].head(20)
    )

# =====================================================
# TAB 4
# =====================================================

with tab4:

    top_rated = (
        apps.groupby("Category")["Rating"]
        .mean()
        .sort_values(ascending=False)
        .head(10)
        .reset_index()
    )

    fig9 = px.bar(
        top_rated,
        x="Category",
        y="Rating",
        title="Highest Rated Categories",
        height=400
    )

    col1, col2 = st.columns(2)

    with col1:
        st.plotly_chart(fig9, use_container_width=True)

    with col2:
        st.subheader("Market Insights")
        st.markdown("""
### Key Findings

✅ Most apps on Google Play are free.

✅ Family, Game, and Tools categories dominate the market.

✅ Higher installs are concentrated in a few popular categories.

✅ Most app ratings are between 4.0 and 4.5.

✅ Positive reviews outweigh negative reviews for most applications.

### Business Recommendations

- Focus on high-demand categories.
- Maintain ratings above 4.0.
- Use user feedback for product improvements.
- Freemium models are more common than paid-only apps.
""")