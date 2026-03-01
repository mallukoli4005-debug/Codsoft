tasks = []
while True:
    print("\n1..Add Task")
    print("2..view Task")
    print("3..Delete Task")
    print("4..Exit!!")

    choice = input("Enter Your Choice :>")
    if choice == "1":
        task = input("Enter Your Task's :>")
        tasks.append(task)
        print("Your Task Added Successfully !")

    elif choice == "2":
        print("\n Your Task :")
        for i in range(len(task)):
            print(i+1,".",tasks[i])

    elif choice == "3":
        num=int(input("Enter Task Number To Delete :>"))

        if 0<num<=len(tasks):
            tasks.pop(num-1)
            print("Task Deleted !")
        else:
            print("Invalid Number/Choice !!!")
    elif choice == "4":
        print("Exiting......!!")
        break
    else:
        print("Invalid Choice !!!!")
