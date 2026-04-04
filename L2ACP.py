#Shutdown function

def shutdown(ans):
    if ans == "Yes":
        print("Shutting Down")
    elif ans == "No":
        print("Abort Shut Down")
    else:
        print("Sorry")

ans = input("Do you want to shutdown the computer (Yes/No): ")
shutdown(ans)