from TaskList import *

def Test_Task_List():
    task_list = TaskList()

    task_list.add_task("Do the dishes tonight")
    task_list.add_task("Take Out the trash")

    task_list.remove_task(0)

    task_list.add_task("Mow the lawn")

    task_list.clear_list()
    
    print(task_list.tasks)

def test_clear_list():
    task_list = TaskList()

    task_list.add_task("a")
    task_list.add_task("b")
    task_list.add_task("c")

    task_list.clear_tasks()

    if len(task_list.tasks) == 0: print("PASSED: tested clear_list")
    else: print("FAILED: tested clear list")



Test_Task_List()