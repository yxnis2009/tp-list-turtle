math = ["Charlie", "Kevin", "Alise", "Bob",  "Leo"]
physics = ["Jack", "Paolo", "Alex", "Bob", "Charlie"]

math.append(input("ENTER A STUDENT TO ADD ON MATH COURSE: "))
physics.insert(2, input("ENTER A STUDENT TO ADD ON PHYSICS COURSE: "))

math.sort()
physics.sort()

print(math, physics)

std_rmv = input("ENTER A STUDENT FROM PHYSICS COURSE: ")

if std_rmv in physics:
    physics.remove(std_rmv)

else:
    print("THIS STUDENT IS NOT ON THIS COURSE.")

print(math, physics)