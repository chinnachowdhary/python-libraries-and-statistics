'''this program contains an objective for sales line
it is also include a rooling mean for trend
a month column for seasonality
a year column for cyclicity'''

# highlighting the trend

# import libraries
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from statsmodels.tsa.seasonal import seasonal_decompose

#generate date range
date_rng=pd.date_range(
    start='2018-01-01',
    end='2023-12-31',
    freq='ME'
)

#simulate sales data with seasonality and noise
np.random.seed(42)

#upward trend
trend=np.linspace(100,300,len(date_rng))

#yearly seasonality
seasonality = 30*np.sin(2*np.pi*date_rng.month/12)

#random noise
noise=np.random.normal(0,8,len(date_rng))

#combine components
sales=trend + seasonality + noise

#create dataframe
df=pd.DataFrame(
    {
        'Date':date_rng,
        'Sales':sales
    }
)
df.set_index('Date',inplace=True)

#Creating month column
df['Month']=df.index.month
monthly_avg=df.groupby('Month')['Sales'].mean()
# plt.figure(figsize=(10,5))
# sns.lineplot(x=monthly_avg.index,y=monthly_avg.values,marker='*',markersize=10)
# plt.show()

#creating year column
df['Year']=df.index.year
yearly_avg=df.groupby('Year')['Sales'].mean()
plt.figure(figsize=(10,5))
# sns.lineplot(x=monthly_avg.index,y=monthly_avg.values,marker='*',markersize=10)
# sns.lineplot(x=yearly_avg.index,y=yearly_avg.values,marker='*',markersize=10)
# plt.show()

#calculating the roolingmean
df['RollingMean']=df['Sales'].rolling(window=12).mean()
print(df)

#calculate the detrended series : sales-trend
# df['detrended']=df['Sales']-df['RollingMean']
# sns.lineplot(x=df.index,y='detrended',data=df)
# plt.axhline(0,color='red',linestyle='--')
# plt.show()

# #perform addictive decomposition
decomposition=seasonal_decompose(
    df['Sales'],
    model='additive',
    period=12
    )

# #perform multiplicative decomposition
# decomposition=seasonal_decompose(
#     df['Sales'],
#     model='multiplicative',
#     period=12
#     )

# decomposition.plot()
# plt.suptitle(
#     'Addictive Decomposition of Monthly Sales',
#     fontsize=14
# ) 
# plt.show()

df['Trend']=decomposition.trend
df['Seasonal']=decomposition.seasonal
df['Residual']=decomposition.resid
df[['Sales','Trend','Residual']].head(15)

# print(sales)
# plt.figure(figsize=(12,6))
# sns.lineplot(x=date_rng,y=trend)
# sns.lineplot(x=date_rng,y=seasonality)
# sns.lineplot(x=date_rng,y=noise)
# sns.lineplot(x=date_rng,y=sales)
# sns.lineplot(x=date_rng,y=trend+seasonality)
# sns.lineplot(data=df,x=df.index,y=df['Sales'])
# sns.lineplot(data=df,x=df.index,y=df['RollingMean'])
# plt.show()

