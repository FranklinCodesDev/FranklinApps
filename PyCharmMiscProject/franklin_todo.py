todos = []
while True:
    task = input("Add task (or 'quit'): ")
    if task == 'quit': break
    todos.append(task)
print("Your tasks:", todos)