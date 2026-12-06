# Students mark analyzer
name = input("Enter a name:")
marks = []

for i in range(5):
    mark = int(input("Enter a mark:"))
    marks.append(mark)

def calculate_total(*i):
    add = sum(i)
    return add
add = calculate_total(*marks)
average = add / 5

if average >= 90:
    grade = "A"
elif average >= 75 and average <= 89:
    grade = "B"
elif average >= 50 and average <= 74:
    grade = "C"
else:
    grade = "Fail"

print("Student Report")
print("Student name:",name )
print("Total marks:", add)
print("Average:",average)
print("Grade:",grade)

