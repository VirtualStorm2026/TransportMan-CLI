# Import libraries
import config
import sys
import os
import json
import time
import shutil
import shlex
import subprocess
import random
import keys
from pathlib import Path

# Whole game cycle, including the save/load system, main menu, and main game loop, in English.

def play():
    
    # Open terminal automatically on Linux systems
    def ensure_terminal():
        # Already inside an interactive terminal
        if sys.stdout and sys.stdout.isatty():
            return
    
        # Prevent infinite respawn loops
        if os.environ.get("APP_TERMINAL_SPAWNED") == "1":
            return
    
        # Build a clean environment so PyInstaller creates a fresh /tmp/_MEI folder
        env = os.environ.copy()
        env["APP_TERMINAL_SPAWNED"] = "1"
    
        if getattr(sys, "frozen", False):
            if "LD_LIBRARY_PATH_ORIG" in env:
                env["LD_LIBRARY_PATH"] = env["LD_LIBRARY_PATH_ORIG"]
            else:
                env.pop("LD_LIBRARY_PATH", None)
    
            # Remove PyInstaller bootloader keys that point to the parent's temp folder
            for key in list(env.keys()):
                if key.startswith(("_MEI", "PYI_", "_PYI")):
                    env.pop(key, None)
    
        executable = sys.executable if getattr(sys, "frozen", False) else os.path.abspath(__file__)
        app_dir = os.path.dirname(executable)
    
        # Change into the binary's directory before running so version.txt and LICENSE are found
        cmd_str = f"cd {shlex.quote(app_dir)} && " + " ".join(
            shlex.quote(arg) for arg in [executable] + sys.argv[1:]
        )
        shell_cmd = f"{cmd_str}; echo ''; read -p 'Press Enter to close...'"
    
        terminals = [
            ["x-terminal-emulator", "-e", "bash", "-c", shell_cmd],
            ["gnome-terminal", "--", "bash", "-c", shell_cmd],
            ["konsole", "-e", "bash", "-c", shell_cmd],
            ["xfce4-terminal", "-x", "bash", "-c", shell_cmd],
            ["alacritty", "-e", "bash", "-c", shell_cmd],
            ["kitty", "bash", "-c", shell_cmd],
            ["xterm", "-e", "bash", "-c", shell_cmd],
        ]
    
        for term_cmd in terminals:
            if shutil.which(term_cmd[0]):
                subprocess.Popen(term_cmd, env=env, cwd=app_dir)
                sys.exit(0)
    
    if __name__ == "__main__":
        ensure_terminal()
    
        # Ensure working directory is always the folder next to the binary
        if getattr(sys, "frozen", False):
            os.chdir(os.path.dirname(sys.executable))
    
    
    # Checks the game version, integrity, and debug system.
    FILE_CHECK_VERSION=config.VERSION_SYSTEM
    DEBUG_SYSTEM_VERSION=config.DEBUG_SYSTEM
    REGISTERED_FILE_CHECK_VERSION="UVFv1.5"
    REGISTERED_DEBUG_SYSTEM_VERSION="SDSv2"

    # Experimental features (not intended for public use)
    env_enableUDS=config.ENABLE_EXPERIMENTAL_UDS
    env_UDSVersion=config.UDS_VERSION
    REGISTERED_UDS_VERSION="UDSv1"

    if env_enableUDS==True and env_UDSVersion==REGISTERED_UDS_VERSION:
        pass
    elif env_enableUDS==True and env_UDSVersion!=REGISTERED_UDS_VERSION:
        print("The program failed an integrity check and cannot start in this state.")
        print("")
        input("Press Enter to exit...")
        sys.exit()
    else:
        pass

    if FILE_CHECK_VERSION==REGISTERED_FILE_CHECK_VERSION:
        pass
    else:
        print("The program failed an integrity check and cannot start in this state.")
        print("")
        input("Press Enter to exit...")
        sys.exit()
    if DEBUG_SYSTEM_VERSION==REGISTERED_DEBUG_SYSTEM_VERSION:
        pass
    else:
        print("The program failed an integrity check and cannot start in this state.")
        print("")
        input("Press Enter to exit...")
        sys.exit()

    CURRENT_VERSION=config.REGISTERED_VERSION
    version_file = Path("version.txt")
    
    # Gets the LICENSE file.
    license_file = Path("LICENSE")
    
    # Checks if everything is OK in order to run.
    if version_file.exists():
        file_version = version_file.read_text(encoding="utf-8").strip("=")
        if file_version==CURRENT_VERSION:
            pass
        else:
            print("The version in version.txt does not match the registered version. This may be due to a modification. Please reinstall the game. Error VM01")
            input("Press Enter to exit...")
            sys.exit()
    else:
        print("The game cannot start without the version file. Error VFNF01")
        input("Press Enter to exit...")
        sys.exit()
            
    if license_file.exists():
        pass
    else:
        print("The game cannot start without the license file. Error LFNF01")
        input("Press Enter to exit...")
        sys.exit()
    
    # Stablishes essential variables.
    
    # Game variables
    onMain = 0
    ingame = 0
    continueOption = 0
    applyChanges=False
    isInfiniteMode = False
    
    # High Score variables
    high_scores = {}
    score = 0
    all_scores = {}
    
    # Save/Current game data
    money = 0
    debugAddMoney=0
    maintenanceS=random.randint(600, 1200)
    maintenanceM=random.randint(1200, 3000)
    maintenanceL=random.randint(3000, 6000)
    totalMaintenance=maintenanceS+maintenanceM+maintenanceL
    busesS = 0
    busesM = 0
    busesL = 0
    buses=busesL+busesM+busesS
    costoS=2000
    costoM=5000
    costoL=10000
    profitS=0
    profitM=0
    profitL=0
    totalProfit=0
    availableTurns = 99
    # Keep stored values unchanged so English and Spanish versions share save files.
    diffList = {
        0: "none",
        1: "Facil",
        2: "Estandar",
        3: "Dificil",
        4: "Infinito"
    }
    diffLabelList = {
        0: "None",
        1: "Easy",
        2: "Standard",
        3: "Hard",
        4: "Infinite"
    }
    diffTurnList = {
        0: 0,
        1: 60,
        2: 35,
        3: 20,
        4: 0
    }
    versionIndex=7
    storedVersionIndex=0
    saveData = {}
    loadedSaveData = {}
    
    # Selection system variables
    seleccion = 0
    debugMenuSeleccion=0
    currentDiff = diffList.get(seleccion)
    initialTurns = diffTurnList.get(seleccion)
    
    # Debug stuff
    debugNames = {
        "rvldev-big2b",
        "grand2x2",
        "areYouOkayTwo",
        "secondInsider2",
        "return.hello.game",
        "keepyoursecretsagain"
    }

    env_savedDefaultLanguage=config.DEFAULT_LANGUAGE
    env_debugIsEnabled=config.ENABLE_DEBUG
    env_ultraDebug=config.ENABLE_UDEBUG
    env_password=config.PASSWORD
    password=""
    isDebugEnabled = False

    # Debug keys
    DKeys="ov3rH4uL4126"

    # Keys for the experimental Ultra Debug System (UDS). These values validate UDS and should not be modified.
    storedDebugKey1=keys.DEBUGKEY1
    storedDebugKey2=keys.DEBUGKEY2
    storedDebugKey3=keys.DEBUGKEY3
    registeredDebugKey1=32
    registeredDebugKey2=12
    registeredDebugKey3=128

    # Upgraded version integrity check
    if registeredDebugKey1==32 and registeredDebugKey2==12 and registeredDebugKey3==128:
        pass
    else:
        print("The program failed an integrity check and cannot start in this state.")
        print("")
        input("Press Enter to exit...")
        sys.exit()

    # Validate keys for the experimental UDS
    if env_enableUDS==True:
        if (storedDebugKey1*registeredDebugKey1==2048) and (storedDebugKey2*registeredDebugKey2==288) and (storedDebugKey3*registeredDebugKey3==3072):
            pass
        else:
            print("The program failed an integrity check and cannot start in this state.")
            print("")
            input("Press Enter to exit...")
            sys.exit()
    
    # Loops and functions
    
    # Clear screen
    def clear_screen():
        if os.name == "nt":
            os.system("cls")
        else:
            os.system("clear")
            
    # Load/Save data screen		
    def main_screen():
        print("Welcome to Transport Manager!")
        print(" ")
        print("1. Start a new game")
        print("2. Load game")
        print("3. Exit")
     
    # Simplification of exit system
    def exitKey(should_exit=True):
        if should_exit==True:
            input("Press Enter to exit...")
        else:
            input("Press Enter to continue...")
     
    clear_screen()
     
    print ( "Loading..." ) 
    
    time.sleep(2)
    
    # Initialization loop
    name = input("Enter your name: ").strip()
    
    # Checks if the typed name is a valid debug name
    
    if name in debugNames and env_debugIsEnabled==True:
        password=str(input("PASSWORD... ").strip())
        if password==env_password:
            password2=str(input("Debug Key... ").strip())
            if password2==DKeys:
                isDebugEnabled=True
                print("Debug enabled.")
            else:
                pass
        else:
            pass
    elif name in debugNames and env_debugIsEnabled==False:
        pass
    elif name not in debugNames and env_debugIsEnabled==True:
        pass
    elif name not in debugNames and env_debugIsEnabled==False:
        pass

    if isDebugEnabled and env_debugIsEnabled==False:
        print("We've detected this program has been tampered and it will not run in this state.")
        exitKey()
        sys.exit()
    
    if isDebugEnabled == True:
        print(f"DEBUG: Name received = {name}")
        print(f"DEBUG: Default language selected: {env_savedDefaultLanguage}")
        print(f"DEBUG: currentDiff value = {diffLabelList.get(seleccion, currentDiff)}")
    
    # High Score file logic
    
    try:  
        with open( "highscores.json", "r", encoding = "utf-8" ) as hsfile:
            print("")
    except FileNotFoundError:
        print("No high score file was found.")
        time.sleep ( 1)
        makeHS = input ( "Would you like to create a high score file? Y/N: " ).lower ( )
        if makeHS == "y":
          print ("Saving... do not close the game.")
          time.sleep ( 2)
          if isDebugEnabled == True:
              print("DEBUG: Writing information to highscores.json...")
        try:
              with open ("highscores.json", "w", encoding = "utf-8") as hsfile:
                  high_scores[name] = score
                  json.dump(high_scores, hsfile, indent = 4)
        except json.JSONDecodeError as e:
              print("The file is corrupt or invalid. Error: HSFC2")
        except PermissionError:
              print("You do not have permission to create the file. Try running as administrator. Error HSPE09")
              exitKey()
              sys.exit()
        except Exception as e:
              print(e)
              print("An unknown error occurred.")
              exitKey()
              sys.exit()
              
    doSave = input("Would you like to save your score? Y/N: ").lower()
    
    # High Score saving logic
    
    if doSave == "y":
        if isDebugEnabled==True and env_ultraDebug==True:
            score=int(input("DEBUG: Type score to save: "))
        print("Saving...")
        time.sleep(2)
        try:
            with open("highscores.json", "r", encoding = "utf-8") as hsfile:
                all_scores = json.load(hsfile)
        except Exception as e:
            print(e)
            print("Something went wrong while saving. Error: HSWF3")
            input("Press Enter to exit... ")
            sys.exit()
        if name not in all_scores or score > int(all_scores[name]):
            all_scores[name] = score
            print("New high score!")
        else:
            print("You did not beat your high score.")
        sorted_scores = dict(sorted(all_scores.items(), key=lambda item: int(item[1]), reverse=True))
        try:
            if isDebugEnabled == True:
                print("DEBUG: Writing information to highscores.json...")
            with open("highscores.json", "w", encoding = "utf-8") as hsfile:
                json.dump(sorted_scores, hsfile, indent = 4)
        except Exception as e:
            print(e)
            print("Something went wrong while saving. Error: HSWF3")
            input("Press Enter to exit...")
            sys.exit()
    else:
        print("Your score will not be saved.")
        
    print("Starting...")
    
    time.sleep(2)
    
    onMain = 1
    
    # Main save/load data loop
    
    while onMain == 1:
        clear_screen()
        main_screen()
        print(" ")
        menuSel = int(input("Select an option: "))
        if menuSel == 1:
            makeSave = str(input("Would you like to start a new game? This will overwrite any existing save! Y/N ").lower())
            if makeSave == "y":
                clear_screen()
                try:
                    with open("save.json", "w", encoding = "utf-8") as saveFile:
                        if isDebugEnabled == True:
                            print("DEBUG: save.json opened")
                        if isDebugEnabled == True and env_ultraDebug==True:
                            try:
                                money = int(input("DEVELOPER: Enter money. "))
                                busesS = int(input("DEVELOPER: Enter the number of small buses. "))
                                busesM = int(input("DEVELOPER: Enter the number of medium buses. "))
                                busesL = int(input("DEVELOPER: Enter the number of large buses. "))
                                availableTurns = int(input("DEVELOPER: Enter available turns. "))
                                seleccion = int(input("DEVELOPER: Enter difficulty (1, 2, 3, 4): "))
                                currentDiff = diffList.get(seleccion)
                                initialTurns = diffTurnList.get(seleccion)
                                versionIndex=int(input("DEVELOPER: Enter save version. "))
                                
                            except TypeError:
                                print("An incorrect data type was entered.")
                                exitKey()
                                sys.exit()
                        else:
                                clear_screen()
                                print("You will always start with 10,000 Pepos, regardless of difficulty.")
                                time.sleep(2)
                                print("Select a difficulty:")
                                print("1: Easy: 60 turns (Recommended for beginners)")
                                print("2: Standard: 35 turns (Ideal for a regular game)")
                                print("3: Hard: 20 turns (For players looking for a challenge)")
                                print("4: Infinite (No turn limit)")
                                seleccion = int(input("Selection: "))
                                try:
                                    if seleccion == 1:
                                        print("Easy difficulty selected.")
                                        print("Saving...")
                                        time.sleep(2)
                                        availableTurns = diffTurnList.get(seleccion)
                                        initialTurns = diffTurnList.get(seleccion)
                                        currentDiff = diffList.get(seleccion)
                                        money = 10000
                                        busesS = 0
                                        busesM = 0
                                        busesL = 0
                                        isInfiniteMode = False
                                        versionIndex=1
                                    elif seleccion == 2:
                                        print("Standard difficulty selected.")
                                        print("Saving...")
                                        time.sleep(2)
                                        availableTurns = diffTurnList.get(seleccion)
                                        initialTurns = diffTurnList.get(seleccion)
                                        currentDiff = diffList.get(seleccion)
                                        money = 10000
                                        busesS = 0
                                        busesM = 0
                                        busesL = 0
                                        isInfiniteMode = False
                                        versionIndex=1
                                    elif seleccion == 3:
                                        print("Hard difficulty selected.")
                                        print("Saving...")
                                        time.sleep(2)
                                        availableTurns = diffTurnList.get(seleccion)
                                        initialTurns = diffTurnList.get(seleccion)
                                        currentDiff = diffList.get(seleccion)
                                        money = 10000
                                        busesS = 0
                                        busesM = 0
                                        busesL = 0
                                        isInfiniteMode = False
                                        versionIndex=1
                                    elif seleccion == 4:
                                        print("Infinite mode selected.")
                                        print("Saving...")
                                        time.sleep(2)
                                        availableTurns = diffTurnList.get(seleccion)
                                        initialTurns = diffTurnList.get(seleccion)
                                        currentDiff = diffList.get(seleccion)
                                        money = 10000
                                        busesS = 0
                                        busesM = 0
                                        busesL = 0
                                        isInfiniteMode = True
                                        versionIndex=1
                                except TypeError:
                                    print("You did not select a valid option.")
                                    exitKey(should_exit=0)
    
                        # Stores save data, ready to save in save.json.
                        saveData[name] = seleccion, availableTurns, initialTurns, currentDiff, money, busesS, busesM, busesL, isInfiniteMode, versionIndex
                        json.dump(saveData, saveFile, indent = 4)
    
                        if isDebugEnabled == True:
                            print("DEBUG: Data saved successfully in save.json.")
    
                        print("The game was saved!")
                        exitKey(should_exit=0)
    
                except json.JSONDecodeError:
                    print("The file is corrupt or has been modified. Error SFME4")
    
                except Exception as e:
                    print(e)
                    print("Something went wrong while creating the save. Error SFME5")
                    input("Press Enter to exit...")
                    sys.exit()
    
        elif menuSel == 2:
            clear_screen()
            print("A saved game will be loaded.")
            print("The save will be loaded from the folder containing the game.")
            print("If no save exists, create one by selecting option 1.")
            print(" ")
    
            doLoadSave = str(input("Would you like to load the save? Y/N: "))
    
            # Save load loop
            if doLoadSave == "y":
                print("Loading save...")
                time.sleep(2)
                try:
                    if isDebugEnabled == True:
                        print("DEBUG: Trying to read save.json...")
    
                    with open("save.json", "r", encoding = "utf-8") as saveFile:
                        saveData = json.load(saveFile)
                        print(f"DEBUG: Data found on save.json: {saveData}")
                        print("Save loaded!")
                        exitKey(should_exit=0)
                        onMain = 0
                        ingame = 1
    
                except FileNotFoundError:
                    print("No save file was found. Please create one using option 1. Error SFLE5")
                    exitKey()
                    sys.exit()
    
                except json.JSONDecodeError as e:
                    print("The save file is corrupt or damaged. Error SFCE6")
                    print(f"Details: {e}")
                    exitKey()
                    sys.exit()
    
                except PermissionError:
                    print("Permission denied. Unable to read the save. Try running as administrator. Error SVPE7")
                    exitKey()
                    sys.exit()
    
                else:
                    pass
    
        elif menuSel == 3:
            sys.exit()
            
    #=================
    # Main game loop
    #=================
    
    clear_screen()
    
    with open("save.json", "r", encoding="utf-8") as loadedSave:
    
        loadedSaveData = json.load(loadedSave)
        user_data = loadedSaveData.get(name)
        if user_data is None:
    
            if isDebugEnabled == True and (
                initialTurns != diffTurnList.get(seleccion)
                or currentDiff != diffList.get(seleccion)
            ):
    
                print(
                    "A modified save was detected. It contains invalid data or is corrupt."
                )
    
                print("Developer mode was detected.")
    
                time.sleep(2)
    
                loadCorruptSave = str(
                    input("Are you sure you want to load this save? Y/N: ")
                )
                if loadCorruptSave == "y":
                    pass
    
                else:
                    print(
                        "The save will not be loaded. Please delete it and/or replace it with an original save. Error STFE"
                    )
    
                    exitKey()
    
                    sys.exit()
    
            print(
                "The file is corrupt or does not belong to this player. Error SUME0"
            )
    
            exitKey()
    
            sys.exit()
    
        seleccion = user_data[0]
    
        availableTurns = user_data[1]
    
        initialTurns = user_data[2]
    
        currentDiff = user_data[3]
    
        if initialTurns == diffTurnList.get(
            seleccion
        ) and currentDiff == diffList.get(seleccion):
            pass
    
        elif isDebugEnabled == True and (
            initialTurns != diffTurnList.get(seleccion)
            or currentDiff != diffList.get(seleccion)
        ):
    
            print(
                "A modified save was detected. It contains invalid data or is corrupt."
            )
    
            print("Developer mode was detected.")
            time.sleep(2)
    
            loadCorruptSave = str(
                input("Are you sure you want to load this save? Y/N: ")
            )
            if loadCorruptSave == "y":
                pass
    
            else:
    
                print(
                    "The save will not be loaded. Please delete it and/or replace it with an original save. Error STFE"
                )
    
                exitKey()
    
                sys.exit()
    
        else:
    
            print("The file is corrupt or has been modified. Error SFTE")
    
            exitKey()
    
            sys.exit()
    
        money = user_data[4]
    
        busesS = user_data[5]
    
        busesM = user_data[6]
    
        busesL = user_data[7]
    
        isInfiniteMode = user_data[8]
        
        storedVersionIndex = user_data[9]
        
        if storedVersionIndex<versionIndex:
            print("This is an old save. It must be migrated to continue.")
            migrateSave=str(input("Migrate save? Y/N "))
            if migrateSave=="y":
                try:
                    with open("save.json", "w", encoding = "utf-8") as saveFile:
                        if isDebugEnabled==True:
                            print("DEBUG: save.json opened.")
                        saveData[name] = seleccion, availableTurns, initialTurns, currentDiff, money, busesS, busesM, busesL, isInfiniteMode, versionIndex
                        json.dump(saveData, saveFile, indent = 4)
                        print("The save has been migrated. Restart the game.")
                        exitKey()
                        sys.exit()
                except Exception as e:
                      print("An unknown error occurred.")
                      exitKey()
                      sys.exit()
            else:
                print("You cannot continue without migrating the save to a current version. Error SWNM01")
                exitKey()
                sys.exit()
        elif storedVersionIndex>versionIndex:
            print("Saves from newer versions cannot be used with older versions. Error SITR01")
            exitKey()
            sys.exit()
        elif storedVersionIndex==versionIndex:
            pass
            
    while ingame == 1:
        
        clear_screen()
        
        if availableTurns==0 or availableTurns<=0:
            ingame=0
        else:
            pass
        
        buses=busesS+busesM+busesL
        
        profitS=random.randint(700, 1700)*busesS
        
        profitM=random.randint(1700, 4600)*busesM
        
        profitL=random.randint(3600, 8400)*busesL
        
        totalProfit=profitS+profitM+profitL

        maintenanceS=random.randint(600, 1200)*busesS

        maintenanceM=random.randint(1200, 3000)*busesM

        maintenanceL=random.randint(3000, 6000)*busesL

        totalMaintenance=maintenanceS+maintenanceM+maintenanceL
        
        if applyChanges==True:
            money+=totalProfit
            applyChanges=False
        else:
            pass

        money-=totalMaintenance
            
        print("MAIN MENU")
        
        print(f"DIFFICULTY: {diffLabelList.get(seleccion, currentDiff)}")
        
        if isDebugEnabled==True:
            print("DEBUG Mode: active")
        else:
            pass
            
        print(f"TURNS REMAINING: {availableTurns}/{initialTurns}")
        
        print(f"Today's earnings: {totalProfit}")

        print(f"Today's maintenance: {totalMaintenance}")

        print(f"Balance: {money}")
        
        print("")
        
        print("OPTIONS")
        
        print("1. My fleet")
        
        print("2. Catalog")
        
        print("3. Test menu (DEBUG required)")
    
        print("4. Save and exit")
        
        try:
            continueOption = int(input("Enter your option: "))
        except TypeError:
            pass
        except Exception as e:
            print(e)
            print("Unknown error. Did you enter a valid option?")
            exitKey(should_exit=0)
    
        clear_screen()
        
        if continueOption == 1:
            # Shows bus information
            print(f"Total buses: {buses}")
            print(f"Small buses: {busesS}")
            print(f"Medium buses: {busesM}")
            print(f"Large buses: {busesL}")
            print(f"Earnings this turn: {totalProfit}")
            print(f"Maintenance this turn: -{totalMaintenance}")
            print(f"Balance: {money}")
            print("")
            print("1. Sell 1 small bus: +$1000")
            print("2. Sell 1 medium bus: +$3000")
            print("3. Sell 1 large bus: +$5000")
            print("4. Back")

            busMenuOption = int(input("Select an option: "))

            if busMenuOption == 1 and busesS > 0:
                money += 1000
                busesS -= 1
                applyChanges = True
                print("You sold a small bus!")
                exitKey(should_exit=0)
            elif busMenuOption == 2 and busesM > 0:
                money += 3000
                busesM -= 1
                applyChanges = True
                print("You sold a medium bus!")
                exitKey(should_exit=0)
            elif busMenuOption == 3 and busesL > 0:
                money += 5000
                busesL -= 1
                applyChanges = True
                print("You sold a large bus!")
                exitKey(should_exit=0)
            elif busMenuOption == 4:
                pass
            else:
                print("Invalid option.")
                exitKey(should_exit=0)

        elif continueOption == 2:
            print("1. Small bus (50 passengers): $2000")
            print("2. Medium bus (80 passengers): $5000")
            print("3. Large bus (100 passengers): $10000")
            print("4. Back")
            
            buyMenuOption=int(input("Select an option: "))
            
            if buyMenuOption==1 and (money==costoS or money>=costoS):
                money-=costoS
                availableTurns-=1
                busesS+=1
                applyChanges=True
                print("You bought a small bus!")
                exitKey(should_exit=0)
            elif buyMenuOption==1 and (money<costoS):
                print("You do not have enough money!")
                exitKey(should_exit=0)
            elif buyMenuOption==2 and (money==costoM or money>=costoM):
                money-=costoM
                availableTurns-=1
                busesM+=1
                applyChanges=True
                print("You bought a medium bus!")
                exitKey(should_exit=0)
            elif buyMenuOption==2 and money<costoM:
                print("You do not have enough money!")
                exitKey(should_exit=0)
            elif buyMenuOption==3 and (money==costoL or money>=costoL):
                money -= costoL
                availableTurns-=1
                busesL += 1
                applyChanges=True
                print("You bought a large bus!")
                exitKey(should_exit=0)
            elif buyMenuOption==3 and money<costoL:
                print("You do not have enough money!")
                exitKey(should_exit=0)
            elif buyMenuOption==4:
                pass
            else:
                pass

        elif continueOption == 3:
            clear_screen()
            if isDebugEnabled==False:
                print("Debug mode is not enabled. Enable it to use this menu.")
                exitKey(should_exit=0)
                
            elif isDebugEnabled==True and env_ultraDebug==False:
                print("Nice try, but that is not enough. Find one more key to unlock this menu.")
                exitKey(should_exit=0)
                
            elif isDebugEnabled==True and env_ultraDebug==True:
                print("TEST MENU: DEBUG MODE")
                print("")
                print("1. Add money")
                print("")
                print("2. Add buses (small)")
                print("")
                print("3. Add buses (medium)")
                print("")
                print("4. Add buses (large)")
                print("")
                print("5. Exit")
                debugMenuSeleccion=int(input(">").strip())
                if debugMenuSeleccion==1:
                    debugAddMoney=int(input("Enter amount: "))
                    money+=debugAddMoney
                elif debugMenuSeleccion==2:
                    debugAddBuses=int(input("Enter the number of small buses: "))
                    busesS+=debugAddBuses
                elif debugMenuSeleccion==3:
                    debugAddBuses=int(input("Enter the number of medium buses: "))
                    busesM+=debugAddBuses
                elif debugMenuSeleccion==4:
                    debugAddBuses=int(input("Enter the number of large buses: "))
                    busesL+=debugAddBuses
                elif debugMenuSeleccion==5:
                    pass

        elif continueOption == 4:
            clear_screen()
            makeSave = str(input("Are you sure you want to exit? Y/N: ").lower())
            if makeSave == "y":
                print("Saving...")
                time.sleep(2)
                try:
                    with open("save.json", "w", encoding = "utf-8") as saveFile:
                        if isDebugEnabled==True:
                            print("DEBUG: save.json opened.")
                        saveData[name] = seleccion, availableTurns, initialTurns, currentDiff, money, busesS, busesM, busesL, isInfiniteMode, versionIndex
                        json.dump(saveData, saveFile, indent = 4)
                        print("Saved!")
                        exitKey()
                        sys.exit()
                except Exception as e:
                    print(e)
                    print("An error occurred.")
                    exitKey()
                    sys.exit()
           
        else:
            pass