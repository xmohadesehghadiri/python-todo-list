
# To-Do List Project

# Store all tasks
todolist = []

while True:
    # Display menu
    print("\n===== TO-DO LIST =====")
    print("1. Add a task")
    print("2. Delete a task")
    print("3. Show tasks")
    print("4. Edit Task")
    print("5. Exit")

    option = int(input("Choose an option: "))

    # Add a new task
    if option == 1:
        add_task = input("Enter your task: ")
        add_task = add_task.strip()
        
        if len(add_task) > 0 :
            todolist.append(add_task)
            print("Task added successfully!")
        else:
            print("Please enter the input correctly!")    

    # Delete a task
    elif option == 2:
        if len(todolist) == 0:
            print("List is empty!")

        else:
            for i in range(len(todolist)):
                print(i + 1, "_", todolist[i])

            delete_task = int(input("Choose task number to delete: "))

            # Check whether the selected number is valid
            if 1 <= delete_task <= len(todolist):
                del todolist[delete_task - 1]
                print("Task deleted successfully!")

                # Show updated task list
                for i in range(len(todolist)):
                    print(i + 1, "_", todolist[i])

            else:
                print("Invalid task number!")

    # Show all tasks
    elif option == 3:
        if len(todolist) == 0:
            print("List is empty!")
        else:
            for i in range(len(todolist)):
                print(i + 1, "_", todolist[i])
                
    #edit a task
    elif option == 4 :
        if len(todolist) != 0:
            
            for i in range(len(todolist)):
                print(i + 1, "_", todolist[i])
            
            edit_task = int(input("Select the task you want to edit:"))
            if 1 <= edit_task <= len(todolist):
                new_task = input(f"{todolist[edit_task - 1]} to : ")
                
                if new_task:
                    todolist[edit_task - 1] = new_task
                    print("Task edit successfully!")
                    
                else:
                    print("Please enter the input correctly!")
                            
            else:
                print("Invalid task number!")
                
            for i in range(len(todolist)):
                print(i + 1, "_", todolist[i]) 
                
        else:                      
            print("List is empty!")
        
        
    # Exit the program
    elif option == 5:
        print("Goodbye!")
        break

    # Handle invalid menu options
    else:
        print("Please choose a valid option!")
