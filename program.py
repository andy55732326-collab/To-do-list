filename = "task.txt"

tasks = []
try:
    file = open(filename,"r")
    for line in file:
        tasks.append(line.strip())
    file.close()
except FileNotFoundError:
    task = []

print("To-Do List Manager")

while True:
    print("")
    print("1. View tasks")
    print("2. Add a task")
    print("3. Mark a task as done")
    print("4. Remove a tasks")
    print("5. Quit")

    choice = input("choose an option: ")

    if choice == "1":
        if len(tasks) == 0:
            print("No Tasks yet!")
        else:
            for i in range(len(tasks)):
                print(i + 1, "-", tasks[i])

    elif choice == "2":
        new_task = input("Enter a new task: ")
        tasks.append(new_task)
        print("Tasks Added!")

    elif choice == "3":
        for i in range(len(tasks)):

            print(i + 1, "-", tasks[i])
            task_number = int(input("Which task number is done?"))  
            index = int(input("Enter the number of the task to mark as done: "))
            tasks[index] = "[Done] " + tasks[index]
            print("Marked as done!")

    elif choice == "4":
        for i in range(len(tasks)):
            print(i + 1, "-", tasks[i])
        task_number = int(input("Which task number do you want to remove? "))
        index = task_number - 1
        removed = tasks.pop(index)
        print("Removed: ", removed)

    elif choice == "s":
        break

    else:
        print("Please choose a valid option. ")

file = open(filename, "w")
for task in tasks:
    file.write(task + "\n")
file.close

print("Tasks saved. Goodbye!!!!")
