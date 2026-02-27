import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
st.title("Recruit Searching")
if st.button("Recruit Searching"):
    df_jk = pd.read_csv('data_tmp/data_jobkorea.csv')
    df_sm = pd.read_csv('data_tmp/data_saramin.csv')
    df = pd.concat([df_jk, df_sm])
    st.dataframe(df[['Site', 'Col_Company', 'Col_Recruit']])
    summary = df['Site'].value_counts().reset_index()
    summary.columns = ['Site', 'Count']
    summary['Ratio'] = (summary['Count'] / summary['Count'].sum() * 100).round(2)
    st.table(summary)
    fig, ax = plt.subplots()
    ax.pie(summary['Count'], autopct='%1.1f%%', startangle=90, colors=['#3366CC', '#99CCFF'])
    st.pyplot(fig)