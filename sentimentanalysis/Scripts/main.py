import streamlit as st
import pandas as pd
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
import plotly.express as px
st.set_page_config(page_title="Sentiment_analysis_system",page_icon="https://cdn-icons-png.flaticon.com/512/9850/9850903.png")
st.title("Sentiment Analysis System")
choice=st.sidebar.selectbox("My menu",("HOME","ANALYSIS","VISUALIZATION"))
if(choice=="HOME"):
    st.write("WELCOME TO HOME PAGE")
    st.image("https://24x7offshoring.com/wp-content/uploads/2022/10/52ad6a11c1dcb1692ff9e321bd520167.gif")
elif(choice=="ANALYSIS"):
    st.write("THIS IS ANALYSIS PAGE")
    url=st.text_input("Enter Google Sheet url")
    cn=st.text_input("Enter Column Name to be analysed")
    btn=st.button("Analyze")
    if btn:
        df=pd.read_csv(url)
        x=df[cn]
        mymodel=SentimentIntensityAnalyzer()
        l=[]
        for k in x:
            pred=mymodel.polarity_scores(k)
            if(pred['compound']>0.01):
                l.append("Positive")
            elif(pred['compound']<-0.01):
                l.append("Negative")
            else:
                l.append("neutral")
        df['sentiment']=l
        df.to_csv("results.csv",index=False)
        st.write("Analysis Successfull and results are saved as results.csv file")
elif(choice=="VISUALIZATION"):
    st.write("THIS IS VISUALIZATION PAGE")
    df=pd.read_csv("results.csv")
    choice2=st.selectbox("Choose Visualization",("None","Table","Pie Chart","Histogram"))
    if(choice2=="Table"):
        st.dataframe(df)
    elif(choice2=="Pie Chart"):
        posper=(len(df[df['sentiment']=="Positive"])/len(df))*100
        negper=(len(df[df['sentiment']=="Negative"])/len(df))*100
        neuper=(len(df[df['sentiment']=="Neutral"])/len(df))*100
        fig=px.pie(values=[posper,negper,neuper],names=["Positive","Negative","Neutral"])
        st.plotly_chart(fig)
    elif(choice2=="Histogram"):
        c=st.selectbox("Choose Column",df.columns)
        fig=px.histogram(x=df[c],color=df["sentiment"])
        st.plotly_chart(fig)
       

