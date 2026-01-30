# Simple Banking System

# Skills Used: variables, lists, if-else, loops, math operators.

user = [ 'Max', '200']
usernameBank = user[0]
userBalance = int(user[1])

username = input("What is you banking username?\n")

while (username == usernameBank):
    print("Welcome to your bank account", username, "!")
    print("Option 1: Check balance")
    print("Option 2: Save Money")
    print("Option 3: Withdraw Money")
    print("Option 4: Exit")
    
    options = int(input("Enter your option below:\n"))

    if (options == 1):
        print("Your account balance is", userBalance)
    elif (options == 2):
        deposit = int(input("Enter the amount you want to deposit:"))
        y = int(deposit + userBalance)
        print("Money deposited successfully, currrent balance is", y)
    elif (options == 3):
        withdraw = int(input("Enter the amount you want to withdraw: "))
        if withdraw >= userBalance:
            print("No Sufficient funds to withdraw")
        
        else:
            x = int(withdraw - userBalance)
            print("Money withdrawn successfully, currrent balance is", x)
        break
    else:
        print("Thanks for visiting our banking facility")
        

else:
    print("Sorry, no user exists!")
