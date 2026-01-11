import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Data Loading and Display
st.title ('Interactive Dashboard')
df = pd.read_csv('test.csv', index_col=0)
if st.button('Show Dataset'):
    st.write(df)


# Data Cleaning
df.dropna(inplace=True)
df.drop_duplicates(inplace=True)


# Data Analysis
if st.button('Show Analysis'):
    aa = df['Gender'].value_counts()
    st.write(aa)

    bb = df['Degree'].value_counts()
    st.write(bb)

    a = df.groupby('Gender')['CGPA'].mean()
    st.write(a)

    b = df.groupby('Gender')['Placement_Status'].value_counts()
    st.write(b)


# Visualization
if st.button('Show Visualizations'):

    x = df.groupby(['Gender', 'Placement_Status']).size().unstack()
    st.bar_chart(x)

    fig1, ax1 = plt.subplots()
    ax1.hist(df['CGPA'], bins = 5)
    st.pyplot(fig1)

    fig2 = plt.figure() 
    sns.boxplot(x=df['CGPA'] , y=df['Placement_Status'])
    st.pyplot(fig2)

    fig3, ax3 = plt.subplots()
    ax3.scatter(df['CGPA'], df['Aptitude_Test_Score'])
    st.pyplot(fig3)

# Projects vs Placement Status Bar Chart
    x1 = df.groupby(['Projects', 'Placement_Status']).size().unstack()
    st.bar_chart(x1)



x_axis = st.selectbox('X-Axis', df.columns)
y_axis = st.selectbox('Y-Axis', df.columns)

fig4, ax1 = plt.subplots()
ax1.scatter(df[x_axis], df[y_axis])
st.pyplot(fig4)