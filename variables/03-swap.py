num1=38
num2=22

print(f"{num1},{num2}")

num1,num2=num2,num1

print(f"{num1},{num2}")

temp=num1
num1=num2
num2=temp

print(f"{num1},{num2}")
