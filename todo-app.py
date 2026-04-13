
# Functions for Features:

# 1. Add Task:
def add_task(tasks):
  task = input("\nEnter a new task: ")
  tasks.append(task) # add the new task to the list.
  print("\n✅ Task added!")

# 2. View Tasks:
def view_tasks(tasks):
  if len(tasks) == 0:
      print("\n❌ No tasks to display.")
  else:
      print("\nTasks:")
      for i in range(len(tasks)):
        print(f"- {i + 1}. {tasks[i]}")

# 3. Delete Task:
def delete_task(tasks):
  if len(tasks) == 0:
      print("\n❌ No tasks to delete.")
      return
    
  print()
  for i in range(len(tasks)):
    print(f"- {i + 1}. {tasks[i]}") 
          
  # - Error handling for invalid input when deleting a task:
  try: 
    index = int(input("\nEnter the task number to delete: "))
    tasks.pop(index - 1)
    print("\n✅ Task deleted!")
    
  except ValueError:
    print("\n❌ Please enter a valid number.")
    
  except IndexError:
    print("\n❌ Task number does not exist! Please try again.")
    
  finally:
    print(f"\n(Returning to main menu...)") # This will execute regardless of whether an error occurred or not, providing feedback to the user.
  

# Main function to run the todo app.
def main():
  tasks = [] # empty list to store tasks.
  
  while True:
    print("\nTodo App")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Delete Task")
    print("4. Quit")
    
    # Get user input for the menu choice:
    choice = input("\nSelect an option (1-4): ")
    
    # 1. Add Task:
    if choice == "1":
      add_task(tasks) # call the add_task function to add a new task.
      
      
    # 2. View Tasks:
    elif choice == "2":
      view_tasks(tasks) # call the view_tasks function to display all tasks.
      
      
    # 3. Delete Task:
    elif choice == "3":
      delete_task(tasks) # call the delete_task function to delete a task.
    
    # 4. Quit the program:
    elif choice == "4":
      print("\nGoodbye!")
      break # Exit the loop and end the program.
    
    
    # - Error handling for invalid menu choice:
    else: 
      print("\n❌ Invalid selection! Please select a valid option (1-4).")
    
    
if __name__ == "__main__":
  main() # call the main function to start the program.