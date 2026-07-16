task = ['Add task','View Tasks','Delete Task','Exit']
asking_ques = True
tasks = []
while  asking_ques:
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Delete Task")
    print("4. Exit")
    choice = int(input("Enter your choice: "))
    if choice == 1:
        task = input("Enter task: ")
        tasks.append(task)
        print("Task added")
    elif choice == 2:
        if len(tasks) == 0:
            print("No tasks added")
        else:
            for i in range(len(tasks)):
                print(i,": ",tasks[i])
    elif choice == 3:
        for j in range(len(tasks)):
            print(j, ": ", tasks[j])
        no_of_task_to_delete = int(input("Enter number of task to delete: "))
        for k in range(no_of_task_to_delete):
            tasks.pop(k)
            print("Task deleted")
    elif choice == 4:
        print("Exit")
        break
        asking_ques = False
    else:
        print("Invalid choice")
