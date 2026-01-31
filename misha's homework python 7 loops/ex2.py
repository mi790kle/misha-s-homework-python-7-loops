while True:
    lower: int = int(input ("enter a lower number: "))
    higher: int = int(input ("enter a higher number: "))
    if higher > lower:
        break
for i in range(lower, higher + 1):
    print(i)