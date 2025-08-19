n = int(input("Enter a number: "))
temp = n   
res = 0
power = len(str(n))

while n > 0:
    digit = n % 10
    res += digit ** power  
    n //= 10

if res == temp:
    print("Armstrong")
else:
    print("Not Armstrong")