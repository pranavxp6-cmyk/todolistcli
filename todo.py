import json
task_list = []
def save_tasks(task_list):
        with open("list.json", "w") as file:
            json.dump(task_list , file)
        return task_list
    
def load_task():
    try:
        with open("list.json" , "r") as file:
            return json.load(file)

    except FileNotFoundError:
        return []

def add_tasks(tasks):
    if tasks == '':
        return 'not yet'
    else:
        dict_ = {
        "tasks" : tasks,
        "markedasdone" : "☓",
                }
        task_list.append(dict_)
        return task_list

def delete_task(task_no ,task_list):

    position = task_no - 1
    if 0 <= position < len(task_list):
        task_list.pop(position)
        print("Task is Deleted")
        return task_list
    else:
        print("task is not in list yet")

def complete_task(task_no , task_list):
    position = task_no - 1
    if 0 <= position < len(task_list):
        task_list[position]['markedasdone'] = "✔"
        print("Done")

    
    else:
        print("task is not yet on the list")

def view_task(task_list):
    if not task_list:
        print("no task due")
    else:
        for position, tasks in enumerate(task_list ,start= 1):
            print(f"{position} {tasks['tasks']}  {tasks['markedasdone']}")
        
task_list = load_task()
while True:
    print("1.add a task")
    print("2.view")
    print("3.quit")
    print("4.to mark as done")
    print("5.to delete the task")
    choice = input("enter the option").lower().strip()
    if choice == "add" or choice == '1':
        tasks = input("enter the task").strip()
        add_tasks(tasks)
        save_tasks(task_list)
        

    elif choice == "view" or choice == '2':
        view_task(task_list)


    elif choice == '3' or choice == "quit":
        break
    
    elif choice == "mark" or choice == '4':
        try:
            task_no = int(input("which task no:"))
            complete_task(task_no,task_list)
            save_tasks(task_list)
        except ValueError:
            print("Invalid")
            

    elif choice == "delete" or choice == '5':
                try:
                    task_no = int(input("which task no:"))
                
                    delete_task(task_no, task_list)
                    save_tasks(task_list)
                except ValueError:
                    print("Invalid")
    else:
        print("invalid choice")





