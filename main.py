import streamlit as st
import plotly.express as px
from nltk.sentiment.vader import SentimentIntensityAnalyzer
import glob

files = sorted(glob.glob("diary/*.txt"))

analyzer=SentimentIntensityAnalyzer()

positivity=[]
negativity=[]
for f in files:
    with open(f) as file:
        content=file.read()
    scores=analyzer.polarity_scores(content)
    positivity.append(scores["pos"])
    negativity.append(scores["neg"])

dates = [name.strip(".txt").strip("diary\/") for name in files]

st.title("Dairy Tone")
st.subheader("Posivity")

pos_figure = px.line (x=dates,y=positivity,
                      labels={"x":"Date","y":"Positivity"})
st.plotly_chart(pos_figure)

st.subheader("Negativity")
neg_figure=px.line(x=dates,y=negativity,
                   labels={"x":"Date","y":"Negativity"})
st.plotly_chart(neg_figure)