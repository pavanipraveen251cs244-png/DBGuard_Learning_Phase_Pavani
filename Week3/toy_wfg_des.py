import heapq
from collections import defaultdict

def DFS(dic,visited,event,path_visited):
    adj_list=dic[event]
    visited.append(event)
    path_visited.append(event)
    for i in adj_list:
        if i in path_visited:
            return False
        return DFS(dic,visited,i,path_visited)
    path_visited.remove(i)
    return True

    
#(sim_time, event_id, event_type, txn_id, item)
#ARRIVE, LOCK_REQ, COMMIT
events=[(2,3,"LOCK_REQ",1,'a'),(10,2,"COMMIT",1,None),(1,1,"ARRIVE",1,None),(1,4,"ARRIVE",2,None),(10,5,"COMMIT",2,None),(3,6,"LOCK_REQ",2,'b'),(5,7,"LOCK_REQ",2,'a'),(6,8,"LOCK_REQ",1,'b')]

h=[]
for event in events:    
    heapq.heappush(h,event)

timestamp=0

d=defaultdict(list)
visited=[]
ordered_list=[]
while h:
    item=heapq.heappop(h)
    timestamp=item[0]
    print(timestamp)
    print(item)
    ordered_list.append(item)

status={'a':[],'b':[]}
for item in ordered_list:

    if(item[2]=="LOCK_REQ"):
        if(status[item[4]]==[]):
            status[item[4]].append(item[3])
        else:
            d[item[3]].extend(status[item[4]])
            status[item[4]].append(item[3])

    if(item[2]=="COMMIT"):
        if(d.get(item[3])):
            continue
        for i in status:
            if item[3] in status[i]:
                status[i].remove(item[3])
        
for i in status:
    print(status[i])
    
path_visited=[]
deadlock=False

for i in d:
    if(i not in visited):
        if(DFS(d,visited,i,path_visited)==False):
            deadlock=True
            break

if(deadlock):
    print("deadlock detected")
else:
    print("transaction successful")