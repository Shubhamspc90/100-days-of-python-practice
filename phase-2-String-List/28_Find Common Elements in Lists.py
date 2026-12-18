l1 = [2,3,4,5,6]
l2 = [3,5,6,7,8]

common=[]
for i in l1:
    if i in l2:
        common.append(i)
   
print(l1)     
print(l2)     
print("COmmon: ",common)