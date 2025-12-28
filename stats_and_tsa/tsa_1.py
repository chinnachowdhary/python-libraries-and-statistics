# import libraries
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

#generate date range
date_rng=pd.date_range(
    start='2018-01-01',
    end='2023-12-31',
    freq='ME'
)

print(date_rng)

#simulate sales data with seasonality and noise
np.random.seed(42)
sales=200+\
    20*np.sin(2*np.pi*date_rng.month/12)+\
        np.random.normal(0,5,len(date_rng))
        
#create dataframe
df=pd.DataFrame(
    {
        'Date':date_rng,
        'Sales':sales
    }
)
df.set_index('Date',inplace=True)
# print(df)

# plt.figure(figsize=(12,6))
# sns.lineplot(data=df,x=df.index,y='Sales')   # graph in screen shot
# plt.show()

# plt.figure(figsize=(12,6))
# sns.lineplot(x=df.index,y=df['Sales'])
# plt.title('Monthly Sales Over Time(2018-2023)',fontsize=14)
# plt.xlabel('Date')
# plt.ylabel('Sales($)')
# plt.grid(True)

# p=np.random.normal(0,5,len(date_rng))
# p=np.sin(2*np.pi*date_rng.month/12)
# p=200+20*np.sin(2*np.pi*date_rng.month/12) + np.random.normal(0,5,len(date_rng))
# sns.lineplot(x=df.index,y=p)
# plt.show()

# sin_x=np.sin(2*np.pi*date_rng.month/12)
# print(sin_x)
# plt.figure(figsize=(10,6))
# sns.lineplot(x=date_rng,y=p)
# plt.show()

plt.figure(figsize=(12,6))
df['Month']=df.index.month
df['Year']=df.index.year
plt.figure(figsize=(10,6))
# sns.lineplot(data=df,x=df.index,y='Sales')
# sns.boxplot(data=df,x='Month',y='Sales')
sns.boxplot(x='Year',y='Sales',data=df)
plt.show()


