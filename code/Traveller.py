#!/usr/bin/env python
# coding: utf-8

# In[ ]:


import pandas as pd
try:
   df=pd.read_csv('bus_data.csv')
except:
    print("File not found")


routes=df["Route"].unique().tolist()
#print(routes)
print("Welcome Traveller!")
print("Enter the number beside the route in which your destination is approximately present")
i=0
for route in routes:
    print(i," ",route)
    i=i+1
c=int(input())
sroute=routes[c]
route_df=df[df["Route"]==sroute]
print("Route:",sroute)
print()
for index, row in route_df.iterrows():
    print("Bus Number:",row["Bus Number"])
    print("No of seats filled:",row["No of filled seats"])
    print("Status:",row["Status"])
    print()

