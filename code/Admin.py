#!/usr/bin/env python
# coding: utf-8

# In[3]:


def write_routes_to_file(routes, filename="routes.txt"):
    """
    routes: list of strings, each string is a route with stoppages
    filename: text file to store routes
    """
    with open(filename, "a", encoding="utf-8") as f:
        for route in routes:
            f.write(route.strip() + "\n")
    print("Routes added successfully!")


def remove_stoppage(filename, route_keyword, stoppage):
    """
    filename: text file storing routes
    route_keyword: any part of the route to identify which route to modify
    stoppage: stoppage to remove from that route
    """
    with open(filename, "r", encoding="utf-8") as f:
        lines = f.readlines()

    modified = False
    for i, line in enumerate(lines):
        if route_keyword in line:
            stoppages = line.strip().split('-')
            if stoppage in stoppages:
                stoppages.remove(stoppage)
                lines[i] = "-".join(stoppages) + "\n"
                modified = True
                print(f"Removed '{stoppage}' from route: {line.strip()}")
            else:
                print(f"'{stoppage}' not found in route: {line.strip()}")
            break  # stop after first match

    if modified:
        with open(filename, "w", encoding="utf-8") as f:
            f.writelines(lines)
    elif not modified:
        print(f"No route found containing '{route_keyword}'.")


def add_stoppage(filename, route_keyword, stoppage, before=None, after=None):
    """
    filename: text file storing routes
    route_keyword: any part of the route to identify which route to modify
    stoppage: stoppage to add
    before/after: optional position to insert
    """
    with open(filename, "r", encoding="utf-8") as f:
        lines = f.readlines()

    modified = False
    for i, line in enumerate(lines):
        if route_keyword in line:
            stoppages = line.strip().split('-')

            if stoppage in stoppages:
                print(f"'{stoppage}' already exists in route: {line.strip()}")
                return
            if before and after and before in stoppages and after in stoppages:
                index_before = stoppages.index(before)
                index_after = stoppages.index(after)
                if index_after == index_before + 1:
                    stoppages.insert(index_before + 1, stoppage)
                    lines[i] = '-'.join(stoppages) + "\n"
                    modified = True
                    print(f"Added '{stoppage}' to route: {line.strip()}")
                    break
            elif before and before in stoppages:
                index = stoppages.index(before)
                stoppages.insert(index, stoppage)
            elif after and after in stoppages:
                index = stoppages.index(after) + 1
                stoppages.insert(index, stoppage)
            else:
                stoppages.append(stoppage)

            lines[i] = "-".join(stoppages) + "\n"
            modified = True
            print(f"Added '{stoppage}' to route: {line.strip()}")
            break  # stop after first match

    if modified:
        with open(filename, "w", encoding="utf-8") as f:
            f.writelines(lines)
    else:
        print(f"No route found containing '{route_keyword}'.")

def find(stoppage, filename="routes.txt"):
    with open(filename, "r", encoding="utf-8") as f:
        lines = f.readlines()
    occur=[]
    for route in lines:
        try:
           index=route.index(stoppage)
        except ValueError as e:
           continue
        else:
          occur.append(route)
    return occur    
#STARTING POINT OF EXECUTION/ INPUT OUTPUT PART
print("Admin Module")
print("1. Add Route")
print("2. Add Stoppage")
print("3. Remove Stoppage")
print("Enter your choice number")
c=int(input())
match(c):
    case 1: 
        routes=[]
        n=int(input("Enter the number of routes to be added.\n"))
        for i in range(0,n):
            route=input()
            routes.append(route)
        write_routes_to_file(routes)
    case 2:
        s=input("Enter stoppage to be added.\n")
        with open("routes.txt", "r", encoding="utf-8") as f:
             lines = f.readlines()
        print("Enter the number beside the route in which u want to add the stoppage.\n")
        for i in range(len(lines)):
            print(i+1," ",lines[i])
        c=int(input())
        r=lines[c-1]
        print("1.Enter stop before the stoppage to be added (if it is at the beginning of the route)\n2.Enter stop after the stoppage to be added (if it is at the end of the route)\n3.Add both. (if it is in between two stops)\nEnter your choice")
        ch=int(input())
        match(ch):
            case 1:
                b=input()
                add_stoppage("routes.txt",r,s,b)
            case 2:
                a=input()
                add_stoppage("routes.txt",r,s,None,a)
            case 3:
                 b=input()
                 a=input()
                 add_stoppage("routes.txt",r,s,b,a)      
    case 3:
        s=input("Enter stoppage to be removed.\n")
        o=find(s)
        print("Stoppage occurs in")
        for i in range(len(o)):
            if(len(o)>1):
               print(i+1," ",o[i])
            else:
                print(o[i])
        if(len(o)>1):
            c=int(input("Enter the route number beside the route in which you want to remove the stop.\n"))
            r=o[c-1]
        remove_stoppage("routes.txt",r,s)


# In[ ]:




