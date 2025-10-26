#List Operations Program
my_list=[]

while True:
    print("\n---List Operations Menu---")
    print("1. Insert an element")
    print("2. Remove an element")
    print("3. Append an element")
    print("4. Display the length of the list")
    print("5. Pop an element")
    print("6. Clear the list")
    print("7. Exit")

    choice=int(input("Select an operation: "))
    if choice==1:
        pos=int(input("Enter position(index):"))
        val=input("Enter value: ")
        my_list.insert(pos,val)
        print("List after inserting: ",my_list)
    elif choice==2:
        val=input("Enter value to remove: ")
        if val in my_list:
            my_list.remove(val)
            print("List after removing: ", my_list)
        else:
            print("Value to found in this list.")
    elif choice==3:
        val=input("Enter value to append: ")
        my_list.append(val)
        print("List after appending: ", my_list)
    elif choice==4:
        print("Length of the list is: ",len(my_list))
    elif choice==5:
        if len(my_list):
            removed=my_list.pop()
            print("Popped element: ",removed)
            print("List after popping: ", my_list)
        else:
            print("List is empty. Nothing to pop.")
    elif choice==6:
        my_list.clear()
        print("List cleared. Now it is: ", my_list)
    elif choice==7:
        print("Exciting program")
        break
    else:
        print("Invalid choice. Please try again")
    
