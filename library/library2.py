import socket
from time import sleep
pc_name=socket.gethostname()

def welcome_message():
    style="*"*(len(pc_name)+6)
    print(f"{style}")
    print(f"** {pc_name} **")
    print(f"{style}")
    
    
def exit_menu():
    sleep(1)
    print("3..")
    sleep(1)
    print("2..")
    sleep(1)
    print("1..")
    print("program dihentikan")
    exit()
    
def tes_exit_menu():
    text="HELLO WELCOME TO MY STORE"
    width=len(text)+10
    style="*"*width
    print(style)
    print(text.center(width))
    print(style)
    
if __name__=="__main__":
    welcome_message()  
    exit_menu()  