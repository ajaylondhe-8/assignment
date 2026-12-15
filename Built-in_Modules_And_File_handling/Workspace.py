import os

print("current working directory: ",os.getcwd())

count=0
for i in os.listdir():
    if i.endswith(".py"):
        print(i)
        count+=1
print("Total python files found : ",count)