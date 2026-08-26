from library import library2
from games import game_tes


library2.tes_exit_menu()
def menu():
    option=int(input("Silahkan pilih menu dibawah ini\n1.Games\n2.Warung mini\n3.Keluar dari program\n\nSilahkan dipilih:"))
    if option==1:
        game_tes.start()
    if option==2:
        pass
    if option==3:
        pass
if __name__=="__main__":
    menu()    
    