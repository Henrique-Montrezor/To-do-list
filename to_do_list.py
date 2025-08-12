to_do_list = []
done_tasks = []


def main():

    while True:
        print('----------------------------')
        print("=========To do List=========")
        print("1- Add a new task")
        print("2- List all tasks")
        print("3- Delete a task")
        print("4- Quit")


        select = int(input("Enter a Option: "))
        
        try:
            match select:
                case 1:
                    add_task()
                    continue

                case 2:
                    list_tasks()
                    continue
                case 3:
                    del_task()
                    continue
                case 4:
                    break

        except ValueError:
            print("Incorrect Value")


def add_task():

    add_task = input("Insert your task: ")
    to_do_list.append(add_task)
    print(f"{add_task} Task Added!")



def del_task():
    print("Insert the # of the task. Ex #0, #1, #2...")
    list_tasks()
    print("----------------------------")

    try:
        delete_task = int(input("Select the # of the task you want to delete: #"))

        if delete_task < len(to_do_list) and delete_task >= 0:
            to_do_list.pop(delete_task)
            print(f'task #{delete_task} was deleted.')

        else:
            print(f"Task to delete #{delete_task} was not found")
    
    except ValueError:
        print("Incorrect Value")



def list_tasks():
    for index ,tasks in enumerate(to_do_list):
        print(f"Task #{index} - {tasks}")
        


if __name__ == "__main__":

    main()

    print("Goodbye!")