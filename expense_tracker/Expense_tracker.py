choice=0
def menu():
    print("Expense Tracker Menu:")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Delete Expense")
    print("4. Exit")
    choice = int(input("Select an option (1-4): "))
    return choice


def add_expense():
    with open ("expenses.txt", "a") as file:
        date = input("Enter date (YYYY-MM-DD): ")
        amount = input("Enter amount: ")
        category = input("Enter category: ")
        expense = f"{date},{amount},{category}\n"
        print("Expense added successfully.")
        file.write(expense)
        return expense


def view_expenses():
     with open ("expenses.txt","r") as file:
        print("Date         Amount     Category\n"+"-"*40) 
        for line in file:
            date,amount,category=(line.strip().split(","))
            print(f"{date:<12} {amount:<10} {category}")
           
    
def delete_expense():
     D_date=input("Enter deleting date(YYYY-MM-DD):")
     kept_lines=""
     found=False
     with open("expenses.txt","r") as file:
        for line in file:
            date,amount,category=line.strip().split(",")
            if D_date!=date:
                kept_lines+=line
            else:
                found=True
        if found==True:
            print("Expense Deleted successfully")
        else:
            print("Date Not Found")
        with open ("expenses.txt", "w") as file:
            file.write(kept_lines)


while True:
    choice = menu()
    if (choice==1):
        add_expense()
    elif (choice==2):
         view_expenses()
    elif (choice==3):
         delete_expense()
    elif (choice==4):
            print("Exiting Expense Tracker. Goodbye!")
            break
               
          












