
choice = ""
tasks = []

while choice != "3":
    print("To Do List")
    print("1.Add Task")
    print("2.View Tasks")
    print("3.Exit")

    choice = input("Choose:")

    if choice == "1":
        print("To Do List")

        task = input("Input Tasks here:")
        tasks.append(task)


    elif  choice == "2":
        print("Tasks Added")
        for task in tasks:
            print(task)

