import os


### file handling
### write mode

# file=open('new.txt','w')
# file.write("python programming")
# file.close()
# print("done")

# file=open('new.txt','w')
# file.write("python programming\n")
# file.write("manish\n")
# file.write("anshul\n")
# file.close()
# print("done")

# file=open('new.txt','w')
# data=['a\n','b\n','c\n']
# file.writelines(data)
# file.close()
# print("done")

## append mode

# file=open('new.txt','a')
# file.write("python programming\n")
# file.write("manish\n")
# file.write("harsh\n")
# file.write("anshul\n")
# file.close()
# print("done")

### (x) exclusive creation mode

# file=open('new2.txt','x')
# file.write("python programming\n")
# print("done")

### read mode

# file=open('new.txt','r')
# print(file.read())
# file.close()

# file=open('new.txt','r')
# print(file.readline())
# file.close()

# file=open('new.txt','r')
# for i in file:
#     print(i)
# file.close()

### r+ means read and write

# file=open('new1.txt',"r+")
# print(file.read())
# file.write("\npython")
# file.close()
# print("done")

### w+ write and read

# file=open('new1.txt',"w+")
# file.write("\npython")
# file.seek(0)
# print(file.read())
# file.close()
# print("done")

### a+ append and read
# file=open('new1.txt',"a+")
# file.write("\nmachine learning")
# file.seek(0)
# print(file.read())
# print("done")

### close file
# file=open('new1.txt','r')
# print(file.read())
# file.close()

### remove file
# os.remove('new1.txt')
# print("done")

# os.remove('new2.txt')
# print("done")

#### rename file
# os.rename('new.txt','machine.txt')
# print("done")

os.rename('machine.txt','new.txt')
print("done")