import streamlit as st
import pandas as pd
import sqlite3


st.set_page_config(
    layout="wide"
)

st.title("Tracker Prices PC")


con = sqlite3.connect("prices.db")
df = pd.read_sql("SELECT * FROM component", con)
df['date'] = pd.to_datetime(df['date'], dayfirst=True)

name_comp= df["name"].unique()

category = st.selectbox(
    "Component",
    ["All"]+list(name_comp)
)

if category == "All":
    st.dataframe(df, column_config={'date': st.column_config.DateColumn(format="DD-MM-YYYY")})
else:
    df_filtrado= df[df['name']==category]
    st.dataframe(df_filtrado, column_config={'date': st.column_config.DateColumn(format="DD-MM-YYYY")})
    st.line_chart(data = df_filtrado, x = 'date', y = 'price')