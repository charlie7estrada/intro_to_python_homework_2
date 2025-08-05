#personal budget calculator
def calculate_budget():
    income = int(input("What is your monthly income?: "))
    rent = int(input("What is your rent?: "))
    food = int(input("How much do you spend on food?: "))
    ent = int(input("How much do you spend on entertainment?: "))
    expenses = rent + food + ent
    total = income - expenses
    print(f"=== BUDGET SUMMARY ===\nMonthly Income: ${income}\nTotal Expenses: ${expenses}\nRemaining Money: ${total}")
    if total < 0:
        print("Budget Advice: You're overspending! Cut back on expenses.")
    elif total < 100:
        print ("Budget Advice: Your budget is tight. Be careful with spending.")
    else: 
        print("Budget Advice: Great job! You have money left over.")

calculate_budget()