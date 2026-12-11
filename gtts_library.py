from gtts import gTTS
import os
print("Smart Budget Tracker")
salary=int(input("How much is your salary?"))
def get_expenses():
    spinding_list=[]
    while True:
        amount=int(input("Enter the amount spent  or enter 0 to done"))
        if amount == 0:
            break
        else:
            spinding_list.append(amount)
    return spinding_list        

my_expenses=get_expenses()
total = sum(my_expenses)
residual = salary - total
print(f"Total spent: {total}")
print(f"The amount you have left is: {residual}")

# فتح ملف نصي باسم 'budget_report.txt' في وضع الـ append لإضافة البيانات
with open("budget_report.txt", "a") as file:
    # نكتب سطر يفصل بين كل مرة نشغل فيها البرنامج
    file.write("\n=== New Budget Report ===\n")
    file.write(f"Salary: {salary}\n")
    file.write(f"Total Spent: {total}\n")
    file.write(f"Amount Left: {residual}\n")
print("💾 Saved successfully to budget_report.txt!")
