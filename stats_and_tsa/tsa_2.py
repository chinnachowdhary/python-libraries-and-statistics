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

# print(sales)
plt.figure(figsize=(12,6))
# sns.lineplot(x=date_rng,y=trend)
# sns.lineplot(x=date_rng,y=seasonality)
# sns.lineplot(x=date_rng,y=noise)
# sns.lineplot(x=date_rng,y=sales)
# sns.lineplot(x=date_rng,y=trend+seasonality)
sns.lineplot(data=df,x=df.index,y=df['Sales'])
plt.show()

