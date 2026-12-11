import json
task_list = []
with open("list.json" , "r") as file:
    task_list = json.load(file)

while True:
    

    print("1.add a task")
    print("2.view")
    print("3.quit")
    print("4.to mark as done")
    print("5.to delete the task")
    choice = input("choose an option").lower().strip()
    if choice == "add" or choice == "1":
        task = input("enter the task").strip()
        if task == '':
            print("hell nah")
        else:
            dict_ = {
                "tasks" : task,
                "markedasdone" : "✗",
            }
            
            task_list.append(dict_)
            with open("list.json", "w") as file:
                json.dump(task_list , file)
        
            
            

          

    elif choice == "view" or choice == "2":
        
        if not task_list:
            print("no task due")
        else:
            for position, tasks in enumerate(task_list ,start= 1):

                if tasks["markedasdone"]:
                    print(f"{position} {tasks["tasks"]}  {tasks["markedasdone"]}")
                else:
                    print(f"{position} {tasks["tasks"]}  {tasks["markedasdone"]}")

    elif choice == "done" or choice == "4":
        try:
            task_no = input("which task no:")
            task_ = int(task_no)
            if 0 <= task_<= len(task_list):
                task_list[task_]["markedasdone"] = "✓"
            else:
                print("task is not yet in list")
                    
        except ValueError:
            print("invalid")
    

    elif choice == "quit" or choice == "3":
        print("program is stopped")
        break
    


    elif  choice == "delete" or choice == "5":
        try:
            task_no = input("which task no:")
            task_ = int(task_no)
            print(task_list)
            if 0 <= task_ <= len(task_list):
                task_list.pop(task_)
                print(task_list)
            else:
                print("task is not in list yet")
        except ValueError:
            print("invalid")
    else:
        print("invalid choice")




