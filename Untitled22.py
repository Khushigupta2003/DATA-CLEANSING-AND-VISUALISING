#!/usr/bin/env python
# coding: utf-8

# In[11]:


import pandas as pd
df = pd.read_csv("DATA_CLEANING_PRACTICE.csv")


# In[12]:


df.head()


# In[13]:


# 2️⃣ Basic Info and Summary
print("📌 Basic Information:")
print(df.info())

print("\n📌 Summary Statistics:")
print(df.describe())

print("\n📌 Missing Values in Each Column:")
print(df.isnull().sum())


# In[15]:


import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from matplotlib.ticker import FuncFormatter



# In[21]:


df.shape


# In[22]:


duplicate_rows_df = df[df.duplicated()]
print("number of duplicate rows: ", duplicate_rows_df.shape)


# In[23]:


df.count()


# In[24]:


df = df.drop_duplicates()
df.head(5)


# In[25]:


print(df.isnull().sum())


# In[26]:


df = df.dropna()    # Dropping the missing values.
df.count()


# In[27]:


print(df.isnull().sum()) 


# In[28]:


import seaborn as sns
sns.boxplot(x=df['Price'])


# In[32]:


import matplotlib.pyplot  as plt


# In[38]:


region_counts = df['Region'].value_counts()
plt.figure(figsize=(10, 6))
region_counts.plot(kind='bar', color='skyblue', edgecolor='black')
plt.title('📊 Region-wise Count of Orders', fontsize=16, fontweight='bold')
plt.xlabel('Region', fontsize=12)
plt.ylabel('Number of Orders', fontsize=12)
plt.xticks(rotation=45)
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.tight_layout()
plt.show()


# In[39]:


import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt


# Check required columns
required_cols = ['Category', 'Product', 'Price']
if not all(col in df.columns for col in required_cols):
    print(f"❌ Please make sure your dataset has columns: {required_cols}")
else:
    # Create a pivot table for heatmap
    pivot_table = df.pivot_table(index='Category', columns='Product', values='Price', aggfunc='mean')

    # Plot the heatmap
    plt.figure(figsize=(12, 6))
    sns.heatmap(pivot_table, annot=True, fmt=".2f", cmap="YlGnBu", linewidths=0.5)

    plt.title('🔥 Category-wise & Product-wise Price Heatmap', fontsize=16, fontweight='bold')
    plt.xlabel('Product', fontsize=12)
    plt.ylabel('Category', fontsize=12)
    plt.tight_layout()
    plt.show()


# In[42]:


# Convert Order Date column to datetime
df['Order Date'] = pd.to_datetime(df['Order Date'], errors='coerce')

# Group data by Order Date and sum the Quantity
date_quantity = df.groupby('Order Date')['Qty'].sum().reset_index()

# Plot the line graph
plt.figure(figsize=(10,6))
plt.plot(date_quantity['Order Date'], date_quantity['Qty'], marker='o', linestyle='-', color='blue')
plt.title('Order Date vs Quantity')
plt.xlabel('Order Date')
plt.ylabel('Total Quantity Ordered')
plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()
plt.show()


# In[ ]:





# In[ ]:




