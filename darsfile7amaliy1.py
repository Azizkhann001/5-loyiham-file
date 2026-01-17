import random

f=open("numbers.txt","w")
for i in range(10):
    son=random.randint(1,100)
    f.write(str(son))
    f.write("\n")
f.close()