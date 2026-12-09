import os
import config
import argparse
from languages import game_en, game_es

try:
    import keys
except ImportError:
    pass
except Exception as e:
    pass

registeredVersion=config.REGISTERED_VERSION
modsDetected=False

parser = argparse.ArgumentParser(description="TransportMan-CLI")
parser.add_argument("--version", action="store_true", help="Show the version of the game")
args = parser.parse_args()

if args.version:
    print(registeredVersion)
    exit()

if config.ENABLE_MODS==True:
    try:
        from mods import mod
        modsDetected=True
    except FileNotFoundError:
        pass
    except Exception as e:
        pass

LANGUAGES={
    "es": game_es,
    "en": game_en
}
if config.LOAD_MOD_DIRECTLY==True and modsDetected==True:
    mod.play()
else:
    pass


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
    if modsDetected==True:
        print("Mods have been detected.")
    print("Select a language to play:")
    print("1. English")
    print("2. Español")
    if modsDetected==True:
        print("3. Load mod")
    print("")
    gameSelection=int(input("Option: ").strip())
    
    if gameSelection==1:
        clear_screen()
        game_en.play()
        break
    elif gameSelection==2:
        clear_screen()
        game_es.play()
        break
    elif gameSelection==3 and modsDetected==True:
        clear_screen()
        print("Are you sure you want to load the mod? Please be sure that you got it from a trusted source and it's safe.")
        runMod=str(input("Run mod? Y/N: ").strip().lower())
        if runMod=="y":
            clear_screen()
            mod.play()
            break
        else:
            pass
    else:
        pass