tasks=[]
while True:
    print("\n-----TO DO LIST APP------")    
    print("1.add task")
    print("2.view task")
    print("3.remove task")
    print("4.exit")
    choice=int(input("enter your choice number:"))
    if choice==1:
        task=input("enter task")
        tasks.append(task)
        print("--successfully task is added--")
    elif choice==2:
        if len(tasks)==0:
            print("--there is no task to view--")
        else:
            print("\n your task")
            for i in range(len(tasks)):
                print(i+1,".",tasks[i])
    elif choice==3:
        if len(tasks)==0:
            print("nothing to remove")
        else:
            for i in range(len(tasks)):
                print(i+1,'.',tasks[i])
            
            remove_task=int(input("enter the task number to be removed:"))
            if 1<=remove_task<=len(tasks):
                tasks.pop(remove_task-1)
                print("task removed")
            else:
                print("invalid task number")
                
    elif choice==4:
        print("existing to do list app")
        break
    else:
        print("invalid choice")