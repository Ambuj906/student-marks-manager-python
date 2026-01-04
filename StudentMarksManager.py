marks=[]
def add():
    score=int(input("enter the marks to store;"))
    marks.append(score)
    print("successfull")
def view():
    if len(marks)==0:
        print("no marks to show")
    else:
        for m in marks:
            print(m)
def stats():
    average=sum(marks)/len(marks)
    highest=max(marks)
    lowest=min(marks)
    print("average is: ",average)
    print("highest is:",highest)
    print("lowest is: ",lowest)
while True:
    print("\n--- STUDENT MARKS MANAGER ---")
    print("1. Add Mark")
    print("2. View Marks")
    print("3. Show Statistics")
    print("4. Exit")
    choice=input("enter an option")
    if choice=="1":
        add()
    elif choice=="2":
        view()
    elif choice=="3":
        if len(marks) == 0:
            print("No marks to analyze")
        else:
            stats()
    elif choice=="4":
        print("exiting program")
        break
    else:
        print("invalid choice")