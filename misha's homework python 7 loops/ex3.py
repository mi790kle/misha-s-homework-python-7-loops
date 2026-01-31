_sum: int = 0
counter: int = 0
_counter: int = 0
for _ in range(10):
    age: int = int(input("Player's age: "))
    if age < 12:
        continue
    if age > 18:
        break
    _sum += age
    counter += 1
    if age > 16:
        _counter += 1
print(counter, "players in the team.", _counter, " of them are older than 16.")
