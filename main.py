task = ['Add task','View Tasks','Delete Task','Exit'] # total options
asking_ques = True # helps to run while loop until user click exit
tasks = [] # helps to add users task
while  asking_ques: # while loops starts
    print("What would you like to do?") # asking user preference
    print("1. Add Task") # printing 1. Add Task option for user to know that if they click 1 they can able to add task
    print("2. View Tasks") # printing 2. view tasks option for user to know that if they click 2 they can able to view task
    print("3. Delete Task") # printing 3. Delete Task option for user to know that if they click 3 they can able to delete task
    print("4. Exit") # printing 4. Exit option for user to  know that if they click they can able to delete task
    print(".......................")
    choice = int(input("Enter your choice: ")) # asking user preference
    if choice == 1: # if the user select one
        task = input("Enter task: ") # getting user's task as input
        tasks.append(task) # appending into users tasks list
        print("Task added") # printing task added for users knowledge
        print(".......................")
    elif choice == 2: # if user select two
        if len(tasks) == 0: # if user didnt add any task
            print("No tasks added") # printing no task is added
            print(".......................")
        else: # if user added task
            for i in range(len(tasks)): # this for loop will execute upto user tasks length
                print((i+1),": ",tasks[i]) # printing all tasks entered by user
            print(".......................")
    elif choice == 3: # if user select 3
        for j in range(len(tasks)): # initiated for loop to show all task
            print((j+1), ": ", tasks[j]) # printing all task
        no_of_task_to_delete = int(input("Enter number of task to delete: ")) # asking the user to delete how many task
        need_to_remove = [] # creating separate list to add what are the task needs to remove
        for k in range(no_of_task_to_delete): # creating for loop to ask  positions to the users for delete task
            position = int(input("Enter position to delete: ")) # asking position to users for delete task
            need_to_remove.append(tasks[position-1]) # adding the task which need to delete in this list
        for m in need_to_remove: # creating for loop to delete task
            tasks.remove(m) # removing the task successfully
        print("Task(s) deleted successfully!") # printing for users knowledge
        print(".......................")
        need_to_remove = []  # again we make the list to empty for running code without error
    elif choice == 4: # if user select 4
        print("Exit") # printing exit to show to the user that this application stops
        break # we are breaking while loop
        asking_ques = False
    else: # if none of them selected or if any user gives number other than this
        print("Invalid choice") # printing as invalid choice
