import json

data_valid = True


def load_tasks():


        global data_valid


        try:
            with open('tasks.json', 'r') as file:
                loaded_task = json.load(file)
            
            if not isinstance(loaded_task,list):
                print('Error 0004 Format File Invalid')
                data_valid = False
                return []

            for task in loaded_task:


                if not isinstance(task,dict):
                    print('Error 0004 Format File Invalid')
                    data_valid = False
                    return []


                if 'name' not in task or 'completed' not in task:
                    print('Error 0005 Missing Required Fields')
                    data_valid = False
                    return []

                if not isinstance(task['name'], str):
                    print('Error 0006: Task Name Must Be a String')
                    data_valid = False
                    return []

                if not isinstance(task['completed'], bool):
                    print('Error 0007: Completion Status Must Be Boolean')
                    data_valid = False
                    return []

            data_valid = True
            return loaded_task
            
                
        except FileNotFoundError:
            data_valid = True
            return []
        except json.JSONDecodeError:
            print('Error 0002 Warning: File is Corrupted ')
            data_valid = False
            return []



def save_tasks():
    if data_valid:
        with open('tasks.json', 'w') as file:
            json.dump(tasks, file)

    else:
        print('Error 0003 Saving: Cancelled Task Data is Invalid')




input("Welcome to Study Flow press enter to continue...")

tasks = load_tasks()

def display_menu():
    upperline()
    size(1)
    lowerline()
    menu_options()
   
def upperline():
    print("-" * 100)
    print("-" * 100)

def size(height):
    for _ in range(height):
        print('STUDYFLOW'.center(100))

def lowerline():
    print("-" * 100)
    print("-" * 100)

def menu_options():
    options = [
        'Add new task',
        'View all task',
        'Complete a task',
        'Delete a task',
        'View Study Statistics',
        'Search tasks',
        'View pending task',
        'About StudyFlow',
        'Exit application',
    ]

    for number, option in enumerate(options, start=1):
        print(f'[{number}], {option}')

def main():
    while True:
        display_menu()
        choice = choice_user()
        if choice == 1:
            print('opening add new task...'.capitalize())
            new_tasks()
        elif choice == 2:
            print('viewing all tasks...'.capitalize())
            view_tasks()
        elif choice == 3:
            print('Completing task...'.capitalize())
            complete_task()
        elif choice == 4:
            print('Deleting a Task....'.capitalize())
            delete_task()
        elif choice == 5:
            print('Viewing study statistics....')
            study_statistics()
        elif choice == 6:
            search_tasks()
        elif choice == 7:
            print('viewing pending tasks...'.capitalize())
            pending_tasks()
        elif choice == 8:
            print('StudyFlow\nCreated by Zyru Blazo\nA personal productivity project designed\nto help students organize their tasks.')
        elif choice == 9:
            confirmation = input('Are you sure to exit (y/n): ').lower()
            if confirmation in ('y','yes'):
                print('Exiting....')
                break
            elif confirmation in ('n','no'):
                print('Continuing...')
                continue
            else:
                print('Invalid input')
                continue
                  
def choice_user():
    while True:
        try:
            choice = int(input('Choose what you like to do?: '))
            if choice < 1 or choice > 9:
                print('Invalid number')
                continue
        except ValueError:
            print('Invalid input')
        else:
            break
    return choice


def new_tasks():
    upperline()
    print('NEW TASKS'.center(100))
    lowerline()
    while True:
        new = input('What would you like to add?: ').strip()

        if not new:
                print('What tasks would have in your mind? ')
                choice = input('To exit NEW TASKS press 3 ')

                if choice in '3':
                    break

                else:
                    continue
        
        task = {
            "name": new,
            "completed": False
        }

        tasks.append(task)
        save_tasks()
        print('Tasks been added successfully...')
        break
    
def view_tasks():
    upperline()
    print('VIEW TASKS'.center(100))
    lowerline()
    if not tasks:
            print("You don't have any tasks yet!")
    else: 
            for number, task in enumerate(tasks, start=1):

                if task["completed"]:
                    status = 'completed'

                else:
                    status = 'pending'
                print(f'[{number}] {task["name"]} is {status}')


def complete_task():
    upperline()
    print('COMPLETE TASKS'.center(100))
    lowerline()
    if not tasks:
        print('You do not have tasks yet....try adding ')
        return 
    
    view_tasks()

    try:
        complete = int(input("What tasks would you like to complete?: "))
        if complete >=1 and complete <= len(tasks):
            done = tasks[complete - 1]

            if done["completed"]:
                print('This task is already completed...')
                return

            logi = input('Is it completed? (y/n): ').lower()

            if logi == 'y':
                done["completed"] = True
                save_tasks()
                print(f"Great job! {done['name']} is completed. 🎉")
            elif logi == 'n':
                done["completed"] = False
                save_tasks()
                print(f"No worries! {done['name']}is still pending.")
            else:
                print("Invalid input. Please enter Y or N.")
        else:
            print('Invalid task number ')
    except ValueError:
        print('Error')

    

def delete_task():
    upperline()
    print('DELETE TASKS'.center(100))
    lowerline()
    if not tasks:
        print('Feels like you have no more tasks left ')
        return
    while True:
        try:
            think = input('Do you wanted to delete something? (y/n): ').lower()
            if think in ('y','yes'):
                view_tasks()
                choose = int(input('Type a number: '))
                if choose >= 1 and choose <= len(tasks):
                    done = tasks.pop(choose - 1)
                    save_tasks()
                    print(f'Deleting.... {done["name"]}')
                    break
                else:
                    print('You should select a number!!! ')
                    continue
            elif think in ('n','no'):
                break
        except ValueError:
            print('Error')

def pending_tasks():
    upperline()
    print('PENDING TASKS'.center(100))
    lowerline()

    if not tasks:
        print("You don't have any tasks yet!")
        return

    found = False

    
    for number, task in enumerate(tasks, start=1):
            
            if not task['completed']:
                found = True
                print(f'[{number}] {task["name"]}')
            
    if not found:
        print('Congratulations! You have no pending tasks.')

def study_statistics():
    upperline()
    print('STUDY STATISTICS'.center(100))
    lowerline()

    if not tasks:
        print("You don't have any tasks yet!")
        return

    completed = 0
    pending = 0

    for number, task in enumerate(tasks, start=1):

            if task['completed']:
                completed += 1

            elif not task['completed']:
                pending += 1


    print(f'Completed: {completed}')
    print(f'Pending: {pending}')

    total = len(tasks)
    print(f'Total tasks: {total}')
    percentage = (completed / total) * 100
    print(f'Completion rate: {percentage:.2f}% ')

def search_tasks():
    if not tasks:
        print("You don't have any tasks yet!")
        return
    search = input('Search: ').lower().strip()


    if not search:
        print('Please add some terms')
        return 

    
    found = False


    for task in tasks:
        if search in task['name'].lower():
            found = True 
            print(task['name'])
            
            
    if not found:
        print('Nothing found...')


main()