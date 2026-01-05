m1 =22
m2 =20
m3 =21
m4 =24
m5 =26

total = m1 + m2 + m3 + m4 + m5

average = int(total / 5)

temp = int(input("What is the temperature right now?"))

if temp < average:
    print("The temperature is under average DON'T WEAR LIGHT CLOTHES")
else: print("The temperature is over average WEAR LIGHT CLOTHES")

print(average)
