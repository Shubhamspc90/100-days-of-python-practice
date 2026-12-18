# list=[2,4,3,5,1,6]
# length= len(list)
# print(length)
# list.sort()
# print(list)

numbers=list(map(int,input("Enter numbers for list: ").split()))
# bubble sort
for i in range(len(numbers)):
    for j in range(len(numbers)-i-1):
        if numbers[j]>numbers[j+1]:
           numbers[j],numbers[j+1]=numbers[j+1],numbers[j]
        
print(numbers)   