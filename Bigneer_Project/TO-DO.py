# -------------------------------------------
#         To-Do APP
# -------------------------------------------
def Show_Menu():
    print("\n--- TO-DO APP ---")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Mark Task as Done")
    print("4. Delete Task")
    print("5. Edit Task")
    print("6. Clear Task")
    print("7. Exit")

# adding task  to to-do list
def add_task():
    task = input("Enter task name: ").strip()
    if not task:
        print("please enter valid task")
    else:
        with open(r"D:\PYTHON_COURSE\PROJECT\todo.txt", 'a', encoding='utf-8') as f:
            f.write(task +"\n")
        print(f"Task '{task}' added successfully!")

#  view all  task that i have stored in to-do list 
def view_tasks():
    all_tasks = []
    with open(r"D:\PYTHON_COURSE\PROJECT\todo.txt", "r", encoding = "utf-8") as f: 
        all_tasks = f.readlines()
        if len(all_tasks)>0:
            print("\nYour To-Do List :")
            for index, task in enumerate(all_tasks, 1):
                print(f"{index}. {task.strip()}")
        else:
            print("\nyour to-do is empty") 
            return

    all_task = []
    with open(r"D:\PYTHON_COURSE\PROJECT\completed_todo.txt", "r", encoding = "utf-8") as f: 
        all_task = f.readlines()
        if len(all_task) >0:
            print("\nYour Completed To-Do List :")
            for index, task in enumerate(all_task, 1):
                print(f"{index}. {task.strip()}")
        else:
            print("\nYou have not completed any task")
            return

#  mark done if task is completed
def mark_done():
    all_tasks=[]
    with open(r"D:\PYTHON_COURSE\PROJECT\todo.txt", "r", encoding = "utf-8") as f:
        all_tasks = f.readlines() 
        if  len(all_tasks)>0:
            for index, task in enumerate(all_tasks, 1):
                task1= task.strip()
                print(f"{index}. {task1}'")

            user_choice = input("Enter the 'index no.' for marking as done :")

            if not user_choice.isdigit() or int(user_choice) > len(all_tasks) or int(user_choice)<1 :
                print("Please enter the index of to-do!")
                return
            else:
                print(f"your task '{all_tasks[int(user_choice)-1].strip()}' is done")
                done_task=all_tasks.pop(int(user_choice)-1)

                # save the complete task in file
                with open(r"D:\PYTHON_COURSE\PROJECT\completed_todo.txt", "a" , encoding = "utf-8") as f_done:
                    f_done.write(done_task)
        else:
            print("Your to-do is empty")
            return
    # Rewrite the incomplete task in file
    with open(r"D:\PYTHON_COURSE\PROJECT\todo.txt", "w", encoding="utf-8") as f:
        for task in all_tasks:
            task1 =task.strip()
            f.write(task1+"\n")
            
# deleting task from to-do file            #    
def delete_task():
    all_tasks=[]
    with open(r"D:\PYTHON_COURSE\PROJECT\todo.txt", "r", encoding = "utf-8") as f:
        all_tasks = f.readlines()
        if len(all_tasks)>0:

            for index, task in enumerate(all_tasks, 1):
                task1= task.strip()
                print(f"{index}. {task.strip()}")

            user_inputs = input("enter the 'index no.' for delete the task :")
            if not user_inputs.isdigit() or int(user_inputs) > len(all_tasks) or int(user_inputs)<1 :
                print("Please enter valid choice!")
                return
            else:
                done_task=all_tasks.pop(int(user_inputs)-1)
                print(f"your  deleted  task is {done_task.strip()}")
        else:
            print("your to-do is  empty")
            return
            
    # Rewrite the incomplete task in file
    with open(r"D:\PYTHON_COURSE\PROJECT\todo.txt", "w", encoding="utf-8") as f:
        for task in all_tasks:
            task1 =task.strip()
            f.write(task1+"\n")
        
def clear_task():
    # the important part is opening the file in "w" mode. That itself empties the file.
    with open(r"D:\PYTHON_COURSE\PROJECT\completed_todo.txt", "w", encoding="utf-8"):
        print("All tasks cleared successfully!")

    
        
def edit_task():
    all_task =[]
    with open (r"D:\PYTHON_COURSE\PROJECT\todo.txt",  "r",encoding="utf-8") as f_edit:
        all_task = f_edit.readlines() 
        for index, task in enumerate(all_task, 1):
            task1= task.strip()
            print(f"{index}. {task1}")

        user_edit_index = input(" Enter the index noo that you edit :")
        if not user_edit_index.isdigit() or int(user_edit_index) > len(all_task) or int(user_edit_index)<1 :
            print("Please enter valid choice!")
            return
        else:
            new_task = input("enter the edited task :")
            all_task[int(user_edit_index)-1] = new_task
            print(f"your edited task is'{new_task}'")

    with open(r"D:\PYTHON_COURSE\PROJECT\todo.txt", "w", encoding="utf-8") as f:
        for task in all_task:
            task1 =task.strip()
            f.write(task1+"\n")
            

            



while True:
    Show_Menu()
    choice = input("Enter your choice: ")

    if choice =="1":
        add_task()
    elif choice == "2":
        view_tasks()
    elif choice == "3":
        mark_done()
    elif choice == "4":
        delete_task()
    elif choice == "5":
        edit_task()
    elif choice == "6":
        clear_task()
    elif choice == "7":
        print("Exiting... Goodbye! ")
        break
    else:
        print("PLEASE Enter Valid Choice! ")