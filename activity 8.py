def shutdown(answer):
    if answer == "yes":
        return "Shutting down...."
    elif answer == "no":
        return "Aborting shutdown"
    else:
        return "Sorry i dont understand"
    
user = input("Do you want to shutdown? ")

print(shutdown(user))