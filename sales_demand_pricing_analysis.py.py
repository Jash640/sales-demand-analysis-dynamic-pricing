#Loading Libraries
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
#Reading csv file and basic observations
data=pd.read_csv('sales_data.csv')
df=pd.DataFrame(data)

print(df.head())
print(df.info())
print(df.isna().sum())

#Data Cleaning
#Convert orderdate to datetime
df['ORDERDATE']=pd.to_datetime(df['ORDERDATE'])
#Considering only shipped products
df=df[df['STATUS']=='Shipped']
#Filling missing values in postal column
df.fillna({'POSTALCODE':0},inplace=True)
#Removing duplicates
df.drop_duplicates(inplace=True)

#Business Metrics
#.Calculating revenue per order
df['REVENUE']=df['QUANTITYORDERED']*df['PRICEEACH']

df['MONTH']=df['ORDERDATE'].dt.to_period('M')

#.Categorizing size of deal
def deal_size(qty):
    if qty<10:
        return 'Small'
    elif qty<50:
        return 'Medium'
    else:
        return 'Large'
    
df['DEAL_SIZE']=df['QUANTITYORDERED'].apply(deal_size)

# Revenue by deal size
revenue_by_size = df.groupby('DEAL_SIZE')['REVENUE'].sum()

# Ensure logical order
revenue_by_size = revenue_by_size.reindex(['Small','Medium','Large'])

#Monthly Aggregation
df['MONTH'] = df['ORDERDATE'].dt.to_period('M').dt.to_timestamp()
monthly_data=df.groupby('MONTH').agg({
    'QUANTITYORDERED':'sum',
    'REVENUE':'sum'
}).reset_index()
monthly_data['DEMAND_INDEX'] = monthly_data['QUANTITYORDERED'] / monthly_data['QUANTITYORDERED'].mean()


#Identifying Peak Sales(Surge Levels)

low = monthly_data['DEMAND_INDEX'].quantile(0.5)   # median
high = monthly_data['DEMAND_INDEX'].quantile(0.8)  # top 20%

def surge_level(pf):
    if pf < low:
        return 'Normal'
    elif pf < high:
        return 'High'
    else:
        return 'Surge'

    
monthly_data['SURGE_LEVEL']=monthly_data['DEMAND_INDEX'].apply(surge_level)
df=df.merge(monthly_data[['MONTH','SURGE_LEVEL']],on='MONTH',how='left')

#Visualization
#Revenue by deal size
plt.figure(figsize=(8,5))
plt.bar(revenue_by_size.index, revenue_by_size.values, color=['skyblue','orange','green'])
plt.title('Revenue by Deal Size')
plt.xlabel('Deal Size')
plt.ylabel('Revenue')
plt.grid(axis='y', alpha=0.3)
plt.show()

#MONTHLY DEMAND BY SURGE LEVEL
plt.figure(figsize=(12,6))
for level, color in zip(['Normal','High','Surge'], ['green','orange','red']):
    subset = monthly_data[monthly_data['SURGE_LEVEL'] == level]
    plt.plot(subset['MONTH'],
             subset['QUANTITYORDERED'],
             marker='o',
             linestyle='-',
             color=color,
             label=level)

plt.title('Monthly Demand by Surge Level')
plt.xlabel('Month')
plt.ylabel('Quantity Ordered')
plt.xticks(rotation=45)
plt.legend(title='Demand Level')
plt.grid(alpha=0.3)
plt.tight_layout()
plt.show()

#plot Revenue trend(Monthly)
plt.figure(figsize=(12,6))
plt.plot(monthly_data['MONTH'],monthly_data['REVENUE'],marker='o',color='green')
plt.xticks(rotation=45)
plt.title('Monthly Revenue Trend')
plt.xlabel('Month')
plt.ylabel('Revenue')
plt.grid(True)
plt.tight_layout()
plt.show()

#Dynamic Pricing simulation
def dynamic_pricing(row):
    if row['SURGE_LEVEL']=='High':
        return row['PRICEEACH']*1.10 #+10%
    elif row['SURGE_LEVEL']=='Surge':
        return row['PRICEEACH']*1.25 #+25%
    else:
        return row['PRICEEACH']
    
df['DYNAMIC_PRICE']=df.apply(dynamic_pricing,axis=1)
df['DYNAMIC_REVENUE']=df['DYNAMIC_PRICE']*df['QUANTITYORDERED']

#Total revenue comparison
total_static=df['REVENUE'].sum()
total_dynamic=df['DYNAMIC_REVENUE'].sum()
print(f'Static Revenue: {total_static}')
print(f'Dynamic Revenue: {total_dynamic}')
print(f'Revenue Increase: {total_dynamic-total_static}')


#Loading Libraries
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
#Reading csv file and basic observations
data=pd.read_csv('sales_data.csv')
df=pd.DataFrame(data)

print(df.head())
print(df.info())
print(df.isna().sum())

#Data Cleaning
#Convert orderdate to datetime
df['ORDERDATE']=pd.to_datetime(df['ORDERDATE'])
#Considering only shipped products
df=df[df['STATUS']=='Shipped']
#Filling missing values in postal column
df.fillna({'POSTALCODE':0},inplace=True)
#Removing duplicates
df.drop_duplicates(inplace=True)

#Business Metrics
#.Calculating revenue per order
df['REVENUE']=df['QUANTITYORDERED']*df['PRICEEACH']

df['MONTH']=df['ORDERDATE'].dt.to_period('M')

#.Categorizing size of deal
def deal_size(qty):
    if qty<10:
        return 'Small'
    elif qty<50:
        return 'Medium'
    else:
        return 'Large'
    
df['DEAL_SIZE']=df['QUANTITYORDERED'].apply(deal_size)

# Revenue by deal size
revenue_by_size = df.groupby('DEAL_SIZE')['REVENUE'].sum()

# Ensure logical order
revenue_by_size = revenue_by_size.reindex(['Small','Medium','Large'])

#Monthly Aggregation
df['MONTH'] = df['ORDERDATE'].dt.to_period('M').dt.to_timestamp()
monthly_data=df.groupby('MONTH').agg({
    'QUANTITYORDERED':'sum',
    'REVENUE':'sum'
}).reset_index()
monthly_data['DEMAND_INDEX'] = monthly_data['QUANTITYORDERED'] / monthly_data['QUANTITYORDERED'].mean()


#Identifying Peak Sales(Surge Levels)

low = monthly_data['DEMAND_INDEX'].quantile(0.5)   # median
high = monthly_data['DEMAND_INDEX'].quantile(0.8)  # top 20%

def surge_level(pf):
    if pf < low:
        return 'Normal'
    elif pf < high:
        return 'High'
    else:
        return 'Surge'

    
monthly_data['SURGE_LEVEL']=monthly_data['DEMAND_INDEX'].apply(surge_level)
df=df.merge(monthly_data[['MONTH','SURGE_LEVEL']],on='MONTH',how='left')

#Visualization
#Revenue by deal size
plt.figure(figsize=(8,5))
plt.bar(revenue_by_size.index, revenue_by_size.values, color=['skyblue','orange','green'])
plt.title('Revenue by Deal Size')
plt.xlabel('Deal Size')
plt.ylabel('Revenue')
plt.grid(axis='y', alpha=0.3)
plt.show()

#MONTHLY DEMAND BY SURGE LEVEL
plt.figure(figsize=(12,6))
for level, color in zip(['Normal','High','Surge'], ['green','orange','red']):
    subset = monthly_data[monthly_data['SURGE_LEVEL'] == level]
    plt.plot(subset['MONTH'],
             subset['QUANTITYORDERED'],
             marker='o',
             linestyle='-',
             color=color,
             label=level)

plt.title('Monthly Demand by Surge Level')
plt.xlabel('Month')
plt.ylabel('Quantity Ordered')
plt.xticks(rotation=45)
plt.legend(title='Demand Level')
plt.grid(alpha=0.3)
plt.tight_layout()
plt.show()

#plot Revenue trend(Monthly)
plt.figure(figsize=(12,6))
plt.plot(monthly_data['MONTH'],monthly_data['REVENUE'],marker='o',color='green')
plt.xticks(rotation=45)
plt.title('Monthly Revenue Trend')
plt.xlabel('Month')
plt.ylabel('Revenue')
plt.grid(True)
plt.tight_layout()
plt.show()

#Dynamic Pricing simulation
def dynamic_pricing(row):
    if row['SURGE_LEVEL']=='High':
        return row['PRICEEACH']*1.10 #+10%
    elif row['SURGE_LEVEL']=='Surge':
        return row['PRICEEACH']*1.25 #+25%
    else:
        return row['PRICEEACH']
    
df['DYNAMIC_PRICE']=df.apply(dynamic_pricing,axis=1)
df['DYNAMIC_REVENUE']=df['DYNAMIC_PRICE']*df['QUANTITYORDERED']

#Total revenue comparison
total_static=df['REVENUE'].sum()
total_dynamic=df['DYNAMIC_REVENUE'].sum()
print(f'Static Revenue: {total_static}')
print(f'Dynamic Revenue: {total_dynamic}')
print(f'Revenue Increase: {total_dynamic-total_static}')


