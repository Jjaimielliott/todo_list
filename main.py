
choice = ""
count = 0
tasks = []



while choice != "4":
    print("To Do List")
    print("1.Add Task")
    print("2.View Tasks")
    print("3.Delete Task")
    print("4.Exit")

    choice = input("Choose:")

    if choice == "1":
        print("To Do List")
        print("-----------")
        task = input("Input Tasks here:")
        tasks.append(task)


    elif  choice == "2":
        print("Tasks Added")
        print("-----------")
        count = 0
        for task in tasks:
            count+=1
            count.pop(task)

    elif choice == "3":
        print("Delete Task")
        print("-----------")
        count=0
        for task in tasks:
            count+=1
            print(count, str(task))
        delete = (input("What Task Requires deletion"))
        pieces = delete.split(",")
        for piece in pieces:
            print(piece, int(piece))
            number_deletion = int(piece)
            real_position= number_deletion - 1
                tasks.pop(real_position)

    elif choice == "4":
        print("GoodBye")
