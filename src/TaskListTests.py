from TaskList import *

def Test_Task_List():
    task_list = TaskList()

    task_list.add_task("Do the dishes tonight")
    task_list.add_task("Take Out the trash")

    task_list.remove_task(0)

    task_list.add_task("Mow the lawn")

    task_list.clear_list()
    
    print(task_list.tasks)
    


Test_Task_List()