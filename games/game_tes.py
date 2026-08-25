import random

def start():
    while True:
        answer_py=random.randint(1,4)
        cave_shape="|_|"
        empty_cave=[cave_shape]*4
        cave=empty_cave.copy()
        cave[answer_py-1]="|0_0|"
        
        empty_cave=' '.join(empty_cave)
        cave=' '.join(cave)
        user_option=int(input(f"Perhatikan cave di bawah ini\n{empty_cave}\ntebak dimana py berada:"))
        if user_option==answer_py:
            print(f"Selamat kamu benar,py berada di {cave}")
        else:
            print(f"kamu kalah,py berada di {cave}")
            
        exit_program=input("masih ingin melanjutkan program[y/n]:")  
        if exit_program=="n":
          exit()
            
        
        

if __name__=="__main__":
    start()
    