import streamlit as st
import sys
import os
import plotly.express as px

# Path fix
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from etl.weather_etl import weather_etl

API_KEY = "f84eee37c2c4ff4a3a3d83e0d5b3e972"

# Page config
st.set_page_config(page_title="Weather Dashboard", layout="wide", page_icon="🌈")

# Modern title
st.markdown("""
    <h1 style='text-align:center; color:#1F2937; font-size:48px; font-family:Arial, sans-serif;'>
        🌈 Modern Weather Dashboard
    </h1>
    <p style='text-align:center; color:#4B5563; font-size:18px;'>Real-time weather metrics with modern UI</p>
""", unsafe_allow_html=True)

# Sidebar
st.sidebar.header("Weather Settings")
city = st.sidebar.text_input("City Name:", "Karachi")
temp_unit = st.sidebar.radio("Temperature Unit:", ("Celsius", "Fahrenheit"))
wind_unit = st.sidebar.radio("Wind Speed Unit:", ("m/s", "km/h"))
pressure_unit = st.sidebar.radio("Pressure Unit:", ("hPa", "atm"))

if st.sidebar.button("Get Weather"):
    try:
        df = weather_etl(
            city, API_KEY,
            temp_unit="F" if temp_unit=="Fahrenheit" else "C",
            wind_unit=wind_unit,
            pressure_unit=pressure_unit
        )

        st.markdown(f"### Current Weather in {city}")

        # Modern cards with pastel colors
        card_style = """
        <div style='padding:25px; margin:10px; border-radius:15px;
                    background-color:{bg}; color:white; text-align:center;
                    font-family:Arial, sans-serif; font-weight:bold;
                    box-shadow: 0px 4px 12px rgba(0,0,0,0.1);'>
            <h3 style='margin-bottom:10px;'>{label}</h3>
            <p style='font-size:28px;'>{value}</p>
        </div>
        """
        colors = ["#60A5FA", "#34D399", "#FBBF24", "#F87171"]
        col1, col2, col3, col4 = st.columns(4)
        col1.markdown(card_style.format(label=df["Parameter"][0], value=f"{df['Value'][0]:.2f}", bg=colors[0]), unsafe_allow_html=True)
        col2.markdown(card_style.format(label=df["Parameter"][1], value=f"{df['Value'][1]:.0f}", bg=colors[1]), unsafe_allow_html=True)
        col3.markdown(card_style.format(label=df["Parameter"][2], value=f"{df['Value'][2]:.2f}", bg=colors[2]), unsafe_allow_html=True)
        col4.markdown(card_style.format(label=df["Parameter"][3], value=f"{df['Value'][3]:.2f}", bg=colors[3]), unsafe_allow_html=True)

        # Table with pastel background
        with st.expander("📊 Weather Data Table"):
            st.dataframe(df.style.set_properties(**{
                'color':'#1F2937', 'background-color':'#E0F2FE', 'border-color':'#A5B4FC', 'font-size':'14px'
            }))

        # Chart with pastel theme
        fig = px.bar(
            df, x="Parameter", y="Value", text="Value", color="Value",
            color_continuous_scale="Tealgrn",
            title=f"Weather Metrics for {city}"
        )
        fig.update_layout(
            title_x=0.5,
            plot_bgcolor='#EFF6FF',
            paper_bgcolor='#EFF6FF',
            font_color='#1F2937'
        )
        st.plotly_chart(fig, use_container_width=True)

    except Exception as e:
        st.error(f"Error: {e}")
