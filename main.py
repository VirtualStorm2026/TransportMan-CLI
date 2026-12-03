import os
import config
from languages import game_es

if config.ENABLE_MODS==True:
	try:
		print("Mod detected. Loading...")
		from mods import mod
		mod.play()
	except FileNotFoundError:
		pass
	except FileExistsError:
		pass
	except Exception as e:
		pass

LANGUAGES={
    "es": game_es,
    "en": game_es
}

def clear_screen():
    if os.name == "nt":
        os.system("cls")
    else:
        os.system("clear")

gameSelection=config.DEFAULT_LANGUAGE

if gameSelection not in LANGUAGES or gameSelection==None:
    pass
else:
    clear_screen()
    LANGUAGES[gameSelection].play()



while True:
    clear_screen()
    print("Mod support is disabled, or not found.")
    print("Select a language to play:")
    print("1. English (not implemented)")
    print("2. Español")
    print("")
    gameSelection=int(input("Option: ").strip())
    
    if gameSelection==1:
        clear_screen()
        input("The english version has not been implemented yet.")
    elif gameSelection==2:
        clear_screen()
        game_es.play()
        break