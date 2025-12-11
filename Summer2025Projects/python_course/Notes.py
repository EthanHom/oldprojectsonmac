def space():
    print()
def spaceX():
    print()
    print("-"*40)
    print()
spaceX()

def printFormatting():

    print("This code makes \n it go to a new line")

    print("This code \t indents")

    print(f"Not exactly sure what this does")
    quotesFix = "this helps"
    print(f"{quotesFix} add other stuff without having to add new quotes")
    print("{quotesFix} now I understand why you use the f")

    greeting = "hello"
    user = "ethan"
    message = "welcome to the Algorithms course"
    print(greeting.upper(), user.capitalize(), message.strip())

    spaceX()
#printFormatting()

def basicMath():

    addition = 2 + 2
    print(addition)

    subtraction = 2 - 1
    print(subtraction)

    division = 3 / 1
    print(division)

    multiplication = 2 * 2
    print(multiplication)

    spaceX()
#basicMath()

def mathImporting():

    import math
    print(math.pow(2,3))

    print(math.log2(32))

    spaceX()
#mathImporting()

def branching():
    choice = input("Press 1 to multiply or 2 to divide -> ")
    num_1 = int(input("Enter first number -> "))
    num_2 = int(input("Enter second number -> "))
    if choice == "1":
        print(f"{num_1} multiplied by {num_2} is: {num_1 * num_2}")
    elif choice == "2":
        print(f"{num_1} divided by {num_2} is {num_1 / num_2}")
    else:
        print("You've made an invalid selection")

    spaceX()
#branching()

def listing():
    my_list = [7, 6, 2, 9, 1, 5, 3, 4, 8]
    print(f"{my_list}")
    print(f"Now printing in order")
    my_list.sort()
    sorted_list = sorted(my_list)
    print((sorted_list))
    # append(), insert(), extend(
    my_list.append(10)
    my_list.insert(4, 25)
    print(my_list)
    my_second_list = ["word 1", "word 2"]
    my_third_list = ["word 3", "word 4"]
    my_second_list.extend(my_third_list)
    print(my_second_list)
    print(my_second_list.pop())
    my_second_list.pop()
    print(my_second_list)
    my_list[-1] = 1000
    print(my_list)
    print(my_list[0:4])
    print(my_list[3:5])
    #reverse
    print(my_list[::-1])
    my_list.reverse()
    print(my_list)
    #loop print
    for item in my_list:
        print(item)
    spaceX()
#listing()

def sets():
    #set
    my_set = {1, 2, 3, 4, "hello",  "world", 5, 6}
    print(my_set)
    space()
    my_dict = {'py': 'python', 'rb': 'ruby', 'js': 'javascript'}
    for key, value in my_dict.items():
        print(f"key is {key}, value is {value}")
    space()
#sets()

def list_comp():
    #generate listing
    #random
    random = "random list"
    print(random.upper())
    from random import randint, choice
    l1 = [randint(1,100) for num in range(100)]
    print(l1)
    space()
    #ordered
    ordered = "ordered list"
    print(ordered.upper())
    l2 = [num for num in range(100)]
    print(l2)
    space()
    #square the numbers
    squared = "squared list"
    print(squared.upper())
    l3 = [num**2 for num in range(100)]
    print(l3)
    space()
    #alphabet
    from string import ascii_lowercase
    alphabet = "alphabet list"
    print(alphabet.upper())
    l4 = [choice(ascii_lowercase) for num in range(100)]
    print(l4)
    spaceX()
#list_comp()

def while_loop():
    true_condition = True
    i = 0
    while i < 10:
        #print("hello")
        print(i)
        i += 1

    while True:
        print("Please choose an option from the list below:")
        print("Press 1 for selection 1")
        print("Press 2 for selection 2")
        print("Press 3 to quit")
        selection = input("Enter your choice -> ")
        if int(selection) == 3:
            break


    spaceX()
#while_loop()

def functions():
    def get_input_from_user():
        func_result = input("Enter your response here -> ")
        #print(f"Your response was {func_result}")
        return func_result

    print("Welcome to the program, what is your name?")
    name_result = get_input_from_user()

    print("What did you think of the food you ate today?")
    food_result = get_input_from_user()

    print("What tv show ending did you dislike the most ever?")
    show_result = get_input_from_user()

    print(f"To summarize: Your name is {name_result.capitalize}, \
you ate {food_result} food today and hated the ending \
of {show_result}")

    spaceX()
#functions()
