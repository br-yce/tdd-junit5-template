def Test_Task_List():
    task_list = TaskList()

    task_list.add_task("Do the dishes tonight.")

    for t in task_list.tasks:
        print(t)
    


Test_Task_List()