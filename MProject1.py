# passward = input("Enter your passward:")
# length = len(passward)
# has_upper=False
# has_lower=False
# has_digit=False
# has_special=False
# score=0
# missing=[]

# for ch in passward :
#         if ch.isupper() :
#            has_upper=True
#         elif ch.islower():
#            has_lower = True
#         elif ch.isdigit():
#            has_digit = True
#         else:
#            has_special = True
           
# if len(passward)>=8:
#     score+=1
# else:
#     missing.append("Should be minimum 8 character")
    
# if has_upper:
#     score +=1
# else:
#     missing.append("Upper character missing")

# if has_lower:
#     score +=1
# else:
#     missing.append("Lower character misiing") 
    
# if has_digit:
#     score +=1
# else:
#     missing.append("Digit missing")
    
# if has_special:
#     score +=1
# else:
#     missing.append("Special character missing")  
    
# if score <=2:
#     strength = "Weak"
# elif score ==3 or score ==4:
#     strength = "Medium"
# else :
#     strength = "Strong" 
    
# print("Passward Strength:", strength)
 
# if strength=="Weak":
#     print("Suggestion: Improve your passward by adding:")
#     for item in missing :
#         print("-", item)
        
#     else:strength=="Medium" 
#     print("You cam make it more strong")
# if missing:
#     print("Missing:")
#     for item in missing :
#         print("-",item)
# else:
#     print("Excellent passward")        
    
    
#MINI PROJECT 2

Tasks=[]

while True: #we have started infinite loop , rokna ho tab break krdenge 
    print("-----TO DO LIST-----") 
    print("1. Add Task")
    print("2. View Task")
    print("3. Delete task")
    print("4. Exit")
    
    a=int(input("Enter a number : "))
    
    if a==1: #add tasks
        task = input("Enter task :")
        Tasks.append(task)
        print("Task added successfuly")
        
    elif a==2:
        if Tasks==[]:
            print("No task available") 
        else:
            print("Your tasks :")
            i=1
            for task in Tasks:
                print(i,".",task)
                i+=1
               
    elif a==3:
        if Tasks==[]:
            print("No tasks to delete")
        else:
            print("Your tasks : ")
            i=1
            for task in Tasks:
                print(i,".",task)
                i+=1
            
            try:    
                num=int(input("Enter task number to delete : "))
                if num>=1 and num<= len(Tasks):
                    Tasks.pop(num-1)
                    print("Task deleted")
                else:
                    print("Invalid task number") 
            except ValueError:  
                print("Please enter a valid number")  
                   
    elif a==4:
        print("Dhanyawaad aapka")
        break
    
    else:
        print("Invalid choice")   
        
    
                          
    
        
       
    
                   
           
           