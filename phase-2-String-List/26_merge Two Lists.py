# method 1
# l1 = [1,2,3,4,5]
# l2 = [6,7,8,9]

# l3 = l1+l2
# print(l3)

# method2

list1 = list(map(int,input("Enter numbers").split()))
print("list1: ",list1)

list2 = list(map(int,input("Enter numbers").split()))
print("list2: ",list2)

list3 = list1 + list2
print("list3: ",list3)
