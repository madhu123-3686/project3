import pandas as pd
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
import plotly.express as px
"""
df=pd.read_csv("https://docs.google.com/spreadsheets/d/1UgTRFSCuh5UfU7Doyto5A3EkwGmfL9Ksz0Xqw5evBJU/export?format=csv&usp=sharing")
x=df["Review"]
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
print(df)
df.to_csv("results.csv",index=False)


df=pd.read_csv("results.csv")
posper=(len(df[df['sentiment']=="Positive"])/len(df))*100
negper=(len(df[df['sentiment']=="Negative"])/len(df))*100
neuper=(len(df[df['sentiment']=="Neutral"])/len(df))*100
fig=px.pie(values=[posper,negper,neuper],names=["Positive","Negative","Neutral"])
fig.show()

"""
df=pd.read_csv("results.csv")
fig=px.histogram(x=df["Gender"],color=df['sentiment'])
fig.show()
