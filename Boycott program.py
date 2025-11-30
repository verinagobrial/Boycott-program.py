options = ["Add new name of product to the boycotted list", "Add new code of product to the boycotted list", "Show boycotted products by name or code", 
           "Show boycotted products name and code together" , "Search for the product by product name" , "Add alternative products by product name" , 
           "Providing an alternative to the product by code" , "Modify the name of a product within the boycotted products" , "Delete a product from the list of boycotted product" , 
           "Arrange the list of boycotted products by name or code" , "Show the number of products on the boycott and alternative list" ,
           "Show a submenu containing 2 text files","Exit the program"]

class boycotted_product:
    def __init__(self, name, code):
        self.name= name
        self.code= code
    #define methods
    def show (self):
        if self.name is not None:
            print ('Boycotted product name'+' '+self.name, end =" ")
        if self.code is not None:
            print('Boycotted product code'+' '+self.code)
        else:
            print()

Alternative_products = ["EAU-6225000 467217 ", "Spuds-6223009 440873", "Big-chips-6222035 205814","Vatika-6224007939444",
                       "Eva Bodysplash-6223001380955","Eva Cream-6223001380139","Healthy Spread-6224010439078",
                       "Spiro Spathis-6225000381612"]

Boycotted_products = [boycotted_product("Pepsi", "6164001011534"), boycotted_product("Seven-Up", "6009803227304"), 
                      boycotted_product("Nestle", "6151100031389"), boycotted_product("CHIPSY", "6009644925445"), 
                      boycotted_product("Cadbury", "6001065600048"), boycotted_product("Galaxy", "6294001820314"),
                      boycotted_product("Nutella", "800500367582"), boycotted_product("Nivea", "4005808166206"),
                      boycotted_product("L'oreal", "6222017038652")]

def get_boycotted_products_names() :
    return [product.name for product in Boycotted_products if product.name is not None]

def get_boycotted_products_codes() :
    return [product.code for product in Boycotted_products if product.code is not None]  

def find_product_by_name(name):
    for x in Boycotted_products:
        if x.name == name: 
            return x
    

while True:
    try:
        answer = input("Start Boycott program? (yes/no): ")
        if answer.lower() == "yes":
            print("Enter the number of your choice:") 
            break 
        elif answer.lower() == "no":
            print("Exiting the program.")
            exit()
        else:
            print("Invalid choice. Please enter yes or no")
    except ValueError:
        print("Invalid input. Please enter a number.")
        break

#option 1
def Add_new_name_of_product_to_the_boycotted_list ():
# Display the current list to the user
    print("Current options:")
    for index, option in enumerate(get_boycotted_products_names(), start=1):
        print(f"{index}. {option}")
# Allow the user to add a new option
    new_option = input("Enter a new option to add: ")
    Boycotted_products.append(boycotted_product(new_option, None))
# Display the updated list
    print("\nUpdated Boycotted_products_name:")
    for index, option in enumerate(get_boycotted_products_names(), start=1):
        print(f"{index}.{option}")

#option 2
def Add_new_code_of_product_to_the_boycotted_list():
# Display the current list to the user
    print("Current options:")
    for index, option in enumerate(get_boycotted_products_codes(), start=1):
        print(f"{index}. {option}")
# Allow the user to add a new option
    new_option = input("Enter a new option to add: ")
    Boycotted_products.append(boycotted_product(None, new_option))
# Display the updated list
    print("\nUpdated Boycotted_products_code:")
    for index, option in enumerate(get_boycotted_products_codes(), start=1):
        print(f"{index}.{option}")

#option 3
def Show_boycotted_products_by_name_or_code():
    user_choice = input("Enter name to print list by name or code to print list by code: ")

    # Check user's choice and print the selected list
    if user_choice == 'name':
        print("You chose list by name :", get_boycotted_products_names())
    elif user_choice == 'code':
        print("You chose list by code :", get_boycotted_products_codes())
    else:
        print("Invalid choice. Please enter name or code.")


#option 4
def Show_boycotted_products_name_and_code_together():
    for x in Boycotted_products:
        x.show()
        
#option 5
def Search_for_the_product_by_product_name():
    search = input("Enter the name of the product:")
    result = find_product_by_name(search)
    if result is None:
        print("no")
    else:
        print("yes")
    
#option 6
def Add_alternative_products_by_product_name():
    # Display the current list to the user
    print("Current options:")
    for index, option in enumerate(Alternative_products, start=1):
        print(f"{index}. {option}")
    # Allow the user to add a new option
    new_option = input("Enter a new option to add: ")
    Alternative_products.append(new_option)
    # Display the updated list
    print("\nUpdated Alternative_products:")
    for index, option in enumerate(Alternative_products, start=1):
        print(f"{index}. {option}")

#option 7
def Providing_an_alternative_to_the_product_by_code():
    def get_alternative_code(code):
        if 700 <= code <= 799:
            return '0542'
        elif 600 <= code <= 699:
            return '0442'
        elif 500 <= code <= 599:
            return '0342'
        elif 400 <= code <= 499:
            return '0242'
        elif 300 <= code <= 399:
            return '0142'
        else:
            return 'Not Defined'
# Example usage
    product_code = int(input("Enter the code: "))
    alternative_code = get_alternative_code(product_code)
    print(f"Alternative code for {product_code} is {alternative_code}")

#option 8
def Modify_the_name_of_a_product_within_the_boycotted_products():
#     index = int(input("Enter the index of the product you want to modify:"))
    old_name = input("Enter the product you want to modify:")
    new_name = input("Enter the new name for the product: ")
    for i in range(0,len(Boycotted_products)):
        if Boycotted_products[i].name == old_name:
            Boycotted_products[i].name = new_name 
            break
#     Boycotted_products[index].name = new_name
    print(get_boycotted_products_names())

#option 9
def Delete_a_product_from_the_list_of_boycotted_product():
    product_to_delete = input("Enter the product you want to delete:")
    Boycotted_products.remove(find_product_by_name(product_to_delete))
    print("Updated boycotted products list:", get_boycotted_products_names())

#option 10
def Arrange_the_list_of_boycotted_products_by_name_or_code():
    user_choice = input("Enter name to arrange list by name or code to arrange list by code: ")

    # Check user's choice and print the selected list
    if user_choice == 'name':
        names = get_boycotted_products_names()
        names.sort()
        print("You choose list by name :", names)
    elif user_choice == 'code':
        codes = get_boycotted_products_codes()
        codes.sort()
        print("You choose list by code :", codes)
    else:
        print("Invalid choice. Please enter name or code.")

#option 11
def Show_the_number_of_products_on_the_boycott_and_alternative_list():
    # Counting the number of products on each list
    num_Boycotted_products_name = len(Boycotted_products)
    num_Alternative_products = len(Alternative_products)
    print("Number of products on the boycott list:", num_Boycotted_products_name)
    print("Number of products on the alternatives list:", num_Alternative_products)

#option 12
def Show_a_submenu_containing_2_text_files():
    submenuOptions = ["Create text file of boycotted products", "Create text file of alternative products"]
    print(submenuOptions[0] + "\n" + submenuOptions[1])
    user_choice = input("Enter the number of your choice: ")

    # Check user's choice and print the selected list
    if user_choice == '1':
        t1=open("boycottedname1.txt","w",encoding="utf8")
        for i in range(0, len(Boycotted_products)):
            t1.write("name: %s " % Boycotted_products[i].name)
            t1.write("code: %s\n" % Boycotted_products[i].code)
        t1.close()
        print("File is created")
        
    elif user_choice == '2':
        t2=open("alternativename1.txt","w")
        for x in Alternative_products:
            t2.write("%s\n" % x)
        t2.close()
        print("File is created")
        
    else:
        print("Invalid choice. Please enter 1 or 2.")
   
#option 13
def  Exit_the_program():
    def exit_program():
        print("Exiting the program...")
        exit()
    user_input = input("Do you want to exit the program? (yes/no): ")
    if user_input.lower() == "yes":
        exit_program()


while True:
    try:
        # Display the options to the user
        print("Choose an option:")
        for index, option in enumerate(options, start=1):
            print(f"{index}. {option}")
        
        # Get user input
        choice = int(input("Enter the number of your choice: "))
        if 1 <= choice <= len(options):
            print("You chose:", options[choice - 1])
            if choice==1:
                Add_new_name_of_product_to_the_boycotted_list ()
            elif choice==2:
                Add_new_code_of_product_to_the_boycotted_list()
            elif choice==3:
                Show_boycotted_products_by_name_or_code()
            elif choice==4:
                Show_boycotted_products_name_and_code_together()
            elif choice==5:
                Search_for_the_product_by_product_name()
            elif choice==6:
                Add_alternative_products_by_product_name()
            elif choice==7:
                Providing_an_alternative_to_the_product_by_code()
            elif choice==8:
                Modify_the_name_of_a_product_within_the_boycotted_products()
            elif choice==9:
                Delete_a_product_from_the_list_of_boycotted_product()
            elif choice==10:
                Arrange_the_list_of_boycotted_products_by_name_or_code()
            elif choice==11:
                Show_the_number_of_products_on_the_boycott_and_alternative_list()
            elif choice==12:
                Show_a_submenu_containing_2_text_files()
            elif choice==13:
                Exit_the_program()
            answer = input("Choose another option? (yes/no): ")
            while answer != "yes":
                if answer == "no":
                    Exit_the_program()
                else:
                    print("Invalid choice. Please enter yes or no")
                answer = input("Choose another option? (yes/no): ")
        else:
            print("Invalid choice. Please enter a number between 1 and 11", len(options))
    except ValueError:
        print("Invalid input. Please enter a number.")