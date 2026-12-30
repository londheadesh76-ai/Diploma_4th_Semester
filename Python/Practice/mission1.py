# Mission 1: Smart Expense Tracker
Expenses=[]
n = int(input("How many Expenses? "))
i=0
while (i<n):
    E=int(input(f"Enter Expense {i+1}:"))
    Expenses.append(E)
    i+=1
TotalExpenses=0
Min=Max=Expenses[0]
flag=0
for _ in Expenses:
    TotalExpenses+=_
    if(_>Max):
        Max=_
    if(_<Min):
        Min=_
    if(_>500):
        flag+=1
print(f"Total Expenses: {TotalExpenses}")
print(f"Average Expenses: {TotalExpenses/n}")
print(f"Highest Expense: {Max}")
print(f"Lowest Expense: {Min}")
print(f"Expenses above 500: {flag}")

