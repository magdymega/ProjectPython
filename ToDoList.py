print ("Welcome To Do_List App")
tasks = []

while True :
    print ("Please Choice Your Task")
    print("1.-> Add Task")
    print("2.-> View Task")
    print("3.-> Delete Task")
    print("4.-> Exitd")

    choice = input("Enter Your Choice From 1 To 4")
    choice = int(choice)
    if choice == "1":
        task = input("Please Enter The Task : ")
        tasks.append(task)
        print("Tasks Added")
    elif choice == "2":
        print(tasks)    
