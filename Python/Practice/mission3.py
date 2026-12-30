# Student Performance Management System
Students = {
}
n=int(input("Enter Number of Students: "))

for _ in range(n):
    name = input(f"Enter {_+1} Student name: ")
    marks= []
    print("Enter marks: ")
    for m in range(5):
        i=input()
        marks.append(i)
    Students[name]=marks
print(Students)

for name, scores in Students.items():
    print(f"Name: " {name})
    print(f"Total: "{calculate_total(score)})


def calculate_total(score):
    return sum(score)
def calculate_avg(score):
    return avg(score)
def 
    