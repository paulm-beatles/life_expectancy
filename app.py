import streamlit as st
st.set_page_config(layout="wide")
import pandas as pd
import plotly.graph_objs as go
import os

DATA_PATH = os.path.join("data", "lifeexpectancy.csv")

@st.cache_data
def load_life_expectancy_data():
    # Skip metadata lines, header is on line 4 (0-based index 3)
    df = pd.read_csv(DATA_PATH, skiprows=3)
    year_cols = [col for col in df.columns if col.isdigit()]
    df_melted = df.melt(
        id_vars=["Country Name", "Country Code"],
        value_vars=year_cols,
        var_name="Year",
        value_name="LifeExpectancy"
    )
    df_melted["Year"] = pd.to_numeric(df_melted["Year"], errors="coerce")
    df_melted["LifeExpectancy"] = pd.to_numeric(df_melted["LifeExpectancy"], errors="coerce")
    df_melted = df_melted.dropna(subset=["LifeExpectancy", "Year"])
    return df_melted

def main():
    st.title("Life Expectancy Explorer")
    df = load_life_expectancy_data()
    countries = df["Country Name"].unique()
    selected_countries = st.sidebar.multiselect(
        "Select countries:",
        options=sorted(countries),
        default=["Aruba"] if "Aruba" in countries else []
    )
    if not selected_countries:
        st.info("Please select at least one country.")
        return
    filtered = df[df["Country Name"].isin(selected_countries)]
    fig = go.Figure()
    for country in selected_countries:
        country_data = filtered[filtered["Country Name"] == country]
        fig.add_trace(go.Scatter(
            x=country_data["Year"],
            y=country_data["LifeExpectancy"],
            mode="lines+markers",
            name=country
        ))
    fig.update_layout(
        xaxis_title="Year",
        yaxis_title="Life Expectancy (years)",
        title="Life Expectancy Over Time",
        legend_title="Country",
        height=600
    )
    st.plotly_chart(fig, use_container_width=True)

if __name__ == "__main__":
    main()
