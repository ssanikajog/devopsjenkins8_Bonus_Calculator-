import sys
if len(sys.argv) == 2:
  sal = float(sys.argv[1])

else:
  sal = 90000

bonus = sal * 0.1
total = sal + bonus
print("Current salary: ", sal)
print("Bonus: ", bonus)
print("Total salary: ", total)
