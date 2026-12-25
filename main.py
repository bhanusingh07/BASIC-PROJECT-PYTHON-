# Basic TO DO list using python 

'''needs function here to shoo the user  
1.Entere your daily tasks 
2.Check your  tasks
3.Completed task (commpleted)
4.Remaining tasks (prnding)
5.Add new tasks 

 '''

task_bucket = [None]

def add_task():
  s = input("Enter your task")
  task_bucket.append(s)
  print("Task is entered succesfully")

def check_task():
 for i in range(len(task_bucket)):
  if task_bucket[i]== None:
   print("Task is empty")
  elif task_bucket != None:
   print("Taskes are : " , task_bucket)

  
print(" \t" \
"1. Add task " \
"2. Check task" \
"3. remove task" \
"4.  out from loop  ")


while True :
 
 choice = int(input("Enter your choice : "))

 match  choice:
   case 1:
     add_task()
   case 2 :
     check_task()
   case 3:
     print("Invslid choice....")
   case 4:
     break 

