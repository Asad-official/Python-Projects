expenses=[] #list of all expenses in form of dictionaries
print("Welcome to Expense Tracker ")

while True:
    print("   =====MENUE=====")
    print("1 Add Expense")
    print("2 view All Expenses")
    print("3 View Total Spendings")
    print("4 Exit")
    print("   ==============")
    choice=int(input("Please Enter your choice :"))
    if(choice==1):
        date=input("Enter Date")
        category=input("Enter your category ? (Food, Travel, books etc)")
        description=input("Enter short description :")
        amount=float(input("Enter the Amount :"))
        expense={
            "date":date,
            "category":category,
            "description":description,
            "amount":amount

        }
        expenses.append(expense)
        print("Expense is added successfuly")

    elif(choice==2):
        if(len(expenses)==0):
            print("No any expenses found add fist")
        else:
            count=1
            for item in expenses:
                print(f"Expense number {count}=>{item['date']},{item['category']},{item['description']},{item['amount']}")
                count=count+1

    elif(choice==3):
        total=0
        for item in expenses:
            total=total+item["amount"]
        print(f"Total expense if : {total}")
    elif(choice==4):
        print("Tracker closed")
        break
    else:
        print("invalid input try again")


