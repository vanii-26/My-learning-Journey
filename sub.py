n=int(input("Enter number of subjects: "))
total=0
for i in range (n):
    marks=int(input(f"Enter marks of subject {i+1}: "))
    total += marks
average = total / n
print("Total marks =", total)
print("Average =", average)