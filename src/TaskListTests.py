from TaskList import *

def Test_Task_List():
    test_clear_list()
    test_add_remove_task()
    test_complete_task()

def test_remove_task_exception():
    task_list = TaskList()

    try:
        task_list.remove_task()
    except IndexError: print("PASSED: Caught IndexError")
    else: print("FAILED: No exception raised")

def test_clear_list():
    task_list = TaskList()

    task_list.add_task("a")
    task_list.add_task("b")
    task_list.add_task("c")

    task_list.clear_tasks()

    if len(task_list.tasks) == 0: print("PASSED: tested clear_list")
    else: print("FAILED: tested clear list")

def test_add_remove_task():
    task_list = TaskList()

    task_list.add_task("Do the dishes tonight")
    task_list.add_task("Take Out the trash")

    task_list.remove_task(0)

    if task_list.tasks[0] == "Take Out the trash": print("PASSED: added and removed tasks")
    else: print("FAILED: added and removed tasks")


def test_complete_task():
    task_list = TaskList()
    task_list.add_task("a")
    task_list.add_task("b")

    task_list.complete_task(0)

    if task_list.tasks[0] == "b": print("PASSED: completed a task")
    else: print("FAILED: completing a task")

Test_Task_List()