print ("Welcome To Do_List App")
tasks = []

while True :
    print ("Please Choice Your Task")
    print("1.-> Add Task")
    print("2.-> View Task")
    print("3.-> Delete Task")
    print("4.-> Exitd")

    choice = input("Enter Your Choice From 1 To 4 : ")
    choice = int(choice)
    if choice == 1 :
        task = input("Please Enter The Task : ")
        tasks.append(task)
        print("Tasks Added")
    elif choice == 2:
        print(tasks)
    elif choice == 3:
        print(tasks)
        task_num = int(input("Enter Task Number You Want To Delete."))
        tasks.pop(task_num -1)     
        print("task is deleted.") 
    elif choice ==4:
        print("Good Bye.")     
    else:
        print("Invalid Choice!")