#!/usr/bin/env python
# coding: utf-8

# In[ ]:


import pandas as pd
try:
   df=pd.read_csv('bus_data.csv')
except:
    print("File not found")

def addbuses(route,n):
    for i in range(n):
        print("Enter bus number")
        num=int(input())
        print("Enter bus status number")
        print("1. Opened")
        print("2. Not Opened")
        s=int(input())
        match(s):
            case 1:
                status="OPENED"
            case 2:
                status="NOT OPENED"
        r={"Route":[route],"Bus Number":[num],"No of filled seats":[0],"Status":[status]}
        new_row=pd.DataFrame(r)
        try:
           new_row.to_csv('bus_data.csv',mode='a',index=False,header=False)
        except:
            print("File does not exist")
        else:
            print("Added Bus number(s) successfully")


def updatestatus(num,status):
       df.loc[df["Bus Number"]==num, "Status"]=status
       try:
           df.to_csv('bus_data.csv',index=False)
       except:
           print("File not found")
       else:
           print("Updated Bus Status successfully")


def addstudents(num):
    if not(df["Bus Number"]==num).any():
         print("Bus not found")
         return
    print("Enter the number of students to be added")
    n=int(input())
    df.loc[df["Bus Number"]==num, "No of filled seats"]+=n
    try:
        df.to_csv('bus_data.csv',index=False)
    except:
        print("File not found")
    else:
        print("Updated number of students in the bus successfully")


# MAIN PROGRAM
with open("routes.txt", "r", encoding="utf-8") as f:
     routes = f.readlines()
while(True):
 print("Welcome to Busman Module:")
 print("1.Add Bus Numbers")
 print("2.Update Bus status (Opened/Not Opened)")
 print("3.Update the number of students in a particular bus")
 print("4.Exit")
 print("Enter your choice from 1 to 4.")
 c=int(input())
 match(c):
     case 1:
         print("Enter the number beside the route in which u want to add the bus number.\n")
         for i in range(len(routes)):
             print(i+1," ",routes[i])
         c=int(input())
         r=routes[c-1]
         print("Enter the number of buses.")
         n=int(input())
         addbuses(r.upper(),n)
     case 2:
         print("Enter the bus number")
         no=int(input())
         if not((df["Bus Number"]==no).any()):
             print("Bus not found")
             continue
         print("Enter bus status number")
         print("1. Opened")
         print("2. Not Opened")
         s=int(input())
         match(s):
             case 1:
                 status="OPENED"
             case 2:
                 status="NOT OPENED"
         updatestatus(no,status)
     case 3:
         print("Enter the bus number")
         no=int(input())
         if not((df["Bus Number"]==no).any()):
             print("Bus not found")
             continue
         addstudents(no)
     case 4:
         print("Exited")
         break

