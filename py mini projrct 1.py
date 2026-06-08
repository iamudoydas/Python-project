#expense tracker project

expenses=[]#list of expenses in form of dictionary
print("Welcome to Expense Tracker : plz. spends less")

while True:
    print("=====Menu=====")
    print("1. Add Expense")
    print("2. View all Expense")
    print("3. View Total Spend")
    print("4. Exit")

    choice=float(input("Enter your choice:"))
    if choice==1:
        print("Add Expense of Item")
        date=input("Enter the date:")
        category=input("Enter the category:")
        Description=input("Enter the Description:")
        amount=int(input("Enter the amount:"))
        expense={
            "date":date,
            "category":category,
            "Description":Description,
            "amount":amount
        }
        expenses.append(expense)
        print("\nExpenses added")

    elif choice==2:
        if(len(expenses)==0):
            print("No expenses added")
        else:
            print("\nALL EXPENSES")
            count=1
            for eachexpense in expenses:
                print(f"Spends:{count}-> \nDate:{eachexpense["date"]}\nCategory:{eachexpense["category"]}\nAmount:{eachexpense["amount"]}\nDescription:{eachexpense["Description"]}")
                count+=1
    elif choice==3:
        total=0
        for eachexpense in expenses:
            total+=eachexpense['amount']
        print(f"Total spends :{total}")
    elif choice==4:
        print("Thank you ,\n Exit")
        break
    else:
        print("Invalid Choice")
        continue