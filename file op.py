file = open('fo1.txt','r')
print(file.read())
file.close()
file = open('fo1.txt','r')
print("\nRead in parts\n")
print(file.read(8))
file.close()


file = open('fo1.txt','a')
file.write("I am CR7")
file.close()

