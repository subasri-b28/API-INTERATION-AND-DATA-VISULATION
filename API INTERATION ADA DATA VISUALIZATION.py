#!/usr/bin/env python
# coding: utf-8

# In[4]:


pip install requests pandas matplotlib seaborn


# In[5]:


import requests

url = "https://jsonplaceholder.typicode.com/posts"
response = requests.get(url)

print(response.status_code)
print(response.json()[:2])  # print first 2 records


# In[6]:


import requests
import pandas as pd

url = "https://jsonplaceholder.typicode.com/posts"
response = requests.get(url)
data = response.json()

df = pd.DataFrame(data)

print(df.head())
print(df.columns)


# In[7]:


post_count = df.groupby("userId")["id"].count().reset_index()
post_count.columns = ["UserID", "Total_Posts"]

print(post_count)


# In[8]:


import matplotlib.pyplot as plt
import seaborn as sns

sns.set(style="whitegrid")

plt.figure(figsize=(10, 6))
sns.barplot(data=post_count, x="UserID", y="Total_Posts")

plt.title("Number of Posts per User")
plt.xlabel("User ID")
plt.ylabel("Total Posts")

plt.show()


# In[9]:


plt.figure(figsize=(14, 6))

# Bar chart
plt.subplot(1, 2, 1)
sns.barplot(data=post_count, x="UserID", y="Total_Posts")
plt.title("Posts per User")

# Line chart
plt.subplot(1, 2, 2)
sns.lineplot(data=post_count, x="UserID", y="Total_Posts", marker="o")
plt.title("Posting Trend")

plt.tight_layout()
plt.show()


# In[ ]:




