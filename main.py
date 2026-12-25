# Basic TO DO list using python 

'''needs function here to shoo the user  
1.Entere your daily tasks 
2.Check your  tasks
3.Completed task (commpleted)
4.Remaining tasks (prnding)
5.Add new tasks 

 '''
task_bucket = []

def add_task():
  task = input("Enter your task : ")
  print("task is added successfully ")

def view_task():
    if task_bucket:
     for task,index in enumerate(task_bucket,start=1):
      print(index,task_bucket)
     else:
      print("No task exist ")

def remove_task():
 item_remove = int(input("Enter task to remove"))
 task_bucket.pop(item_remove)



def completed_task():
  if len(task_bucket)==0:
    print("Task listt is emmpty ")


def remainig_task():
  print("Remeaning tasks are : ")

def menu ():
 print("#========TASK MANAGER ===========# \t" \
 "1. Add task " \
 "2. view task " \
 "3. remove an task " \
 "4. completed task " \
 "5. remaining task" \
 "6. exit ")


 while True:  
   choice = int(input("ENter your choice here : "))
   match choice:
     case 1 :
      add_task()
     case 2 :
       view_task()
     case 3 :
       remove_task()
     case 4 :
       completed_task()
     case 7 :
       break 

menu()

