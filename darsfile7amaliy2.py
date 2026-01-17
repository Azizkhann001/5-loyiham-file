import math
import os
os.system("cls")

f1=open("file.txt")
f2=open("ildiz.txt","w")

sonlar=f1.read().split()
yangi=[]
for i in sonlar: 
    f2.write(' ' + str(int(math.sqrt(int(i)))))

f1.close()
f2.close()