import os 
os.system("cls")
f1=open("countries.txt")
f2=open("capitals.txt")
f3=open("yangi.txt", "a")

countries = f1.read().split()
capitals= f2.read().split()

for i in range(5):
    f3.write(countries[i])
    f3.write("-")
    f3.write(capitals[i])
    f3.write("\n")
   
f1.close()
f2.close()
f3.close()

