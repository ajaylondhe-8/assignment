import os
m="counter.txt"
if os.path.exists(m):
    with open(m,"r") as f:
        count= int(f.read())+1
    with open(m,"w") as f:
        f.write(str(count))
    print(f"this script has been run {count} times")
else:
    with open(m,"w") as f:
        f.write("1")