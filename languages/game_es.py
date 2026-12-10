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

# Whole game cycle, including save/load system, main menu and main game loop, for spanish language. This is the main game file.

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
    
    
    # Checks the game version, integrity and debug system.
    FILE_CHECK_VERSION=config.VERSION_SYSTEM
    DEBUG_SYSTEM_VERSION=config.DEBUG_SYSTEM
    REGISTERED_FILE_CHECK_VERSION="UVFv1.5"
    REGISTERED_DEBUG_SYSTEM_VERSION="SDSv2"

    # Experimental features (not meant to be used by the public)

    env_enableUDS=config.ENABLE_EXPERIMENTAL_UDS
    env_UDSVersion=config.UDS_VERSION
    REGISTERED_UDS_VERSION="UDSv1"

    if env_enableUDS==True and env_UDSVersion==REGISTERED_UDS_VERSION:
        pass
    elif env_enableUDS==True and env_UDSVersion!=REGISTERED_UDS_VERSION:
        print("El programa ha encontrado un fallo de comparacion y no iniciara en este estado. (3)")
        print("")
        input("Presione alguna tecla para salir...")
        sys.exit()
    else:
        pass
    
    if FILE_CHECK_VERSION==REGISTERED_FILE_CHECK_VERSION:
        pass
    else:
        print("El programa ha encontrado un fallo de comparacion y no iniciara en este estado. (2)")
        print("")
        input("Presione alguna tecla para salir...")
        sys.exit()
    if DEBUG_SYSTEM_VERSION==REGISTERED_DEBUG_SYSTEM_VERSION:
        pass
    else:
        print("El programa ha encontrado un fallo de comparacion y no iniciara en este estado. (1)")
        print("")
        input("Presione alguna tecla para salir...")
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
            print("La version en version.txt es diferente a la registrada. Puede deberse por alguna modificacion. Por favor reinstale el juego. Error VM01")
            input("Presione alguna tecla para salir...")
            sys.exit()
    else:
        print("El juego no iniciara si no esta el archivo de version. Error VFNF01")
        input("Presione alguna tecla para salir...")
        sys.exit()
            
    if license_file.exists():
        pass
    else:
        print("El juego no iniciara si no esta el archivo de licencia. Error LFNF01")
        input("Presione alguna tecla para salir...")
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
    diffList = {
        0: "none",
        1: "Facil",
        2: "Estandar",
        3: "Dificil",
        4: "Infinito"
    }
    diffTurnList = {
        0: 0,
        1: 60,
        2: 35,
        3: 20,
        4: 0
    }
    busMenuContinueOption=0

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

    # Keys
    DKeys="ov3rH4uL4126"

    # Keys used for the experimental Ultra Debug System (UDS). These keys are used to validate the UDS and are not meant to be used by the public. These keys are stored in keys.py and are not meant to be modified. If you modify these keys, the game will not run. Only enable this if you know what you're doing.
    storedDebugKey1=keys.DEBUGKEY1
    storedDebugKey2=keys.DEBUGKEY2
    storedDebugKey3=keys.DEBUGKEY3
    registeredDebugKey1=32
    registeredDebugKey2=12
    registeredDebugKey3=128

    # Upgraded Version Functions v2 integrity check.

    if registeredDebugKey1==32 and registeredDebugKey2==12 and registeredDebugKey3==128:
        pass
    else:
        print("El programa ha encontrado un fallo de comparacion y no iniciara en este estado.")
        print("")
        input("Presione alguna tecla para salir...")
        sys.exit()

    # Key validation for the experimental Ultra Debug System (UDS)

    if env_enableUDS==True:

        if (storedDebugKey1*registeredDebugKey1==2048) and (storedDebugKey2*registeredDebugKey2==288) and (storedDebugKey3*registeredDebugKey3==3072):
            pass
        else:
            print("El programa ha encontrado un fallo de comparacion y no iniciara en este estado.")
            print("")
            input("Presione alguna tecla para salir...")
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
        print("Bienvenido a Transport Manager!")
        print(" ")
        print("1. Crear partida")
        print("2. Cargar partida")
        print("3. Salir")
     
    # Simplification of exit system
    def exitKey(should_exit=True):
        if should_exit==True:
            input("Presione cualquier tecla para salir...")
        else:
            input("Presione cualquier tecla para continuar...")
     
    clear_screen()
     
    print ( "Cargando..." ) 
    
    time.sleep(2)
    
    # Initialization loop
    name = input("Introduce tu nombre: ").strip()
    
    # Checks if the typed name is a valid debug name
    
    if name in debugNames and env_debugIsEnabled==True:
        password=str(input("CONTRASEÑA... ").strip())
        if password==env_password:
            password2=str(input("Debug Key... ").strip())
            if password2==DKeys:
                isDebugEnabled=True
                print("Debug activado.")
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
        print(f"DEBUG: currentDiff value = {currentDiff}")
    
    # High Score file logic
    
    try:  
        with open( "highscores.json", "r", encoding = "utf-8" ) as hsfile:
            print("")
    except FileNotFoundError:
        print ( "No se ha encontrado un archivo de puntaje." )
        time.sleep ( 1)
        makeHS = input ( "Desea crear un archivo de puntaje? Y/N: " ).lower ( )
        if makeHS == "y":
          print ("Guardando... no cierres el programa.")
          time.sleep ( 2)
          if isDebugEnabled == True:
              print("DEBUG: Writing information to highscores.json...")
        try:
              with open ("highscores.json", "w", encoding = "utf-8") as hsfile:
                  high_scores[name] = score
                  json.dump(high_scores, hsfile, indent = 4)
        except json.JSONDecodeError as e:
              print("El archivo es corrupto o no valido. Error: HSFC2")
        except PermissionError:
              print("No se tiene los permisos necesarios para crear el archivo. Intenta iniciar en Administrador? Error HSPE09")
              exitKey()
              sys.exit()
        except Exception as e:
              print(e)
              print("Ocurrio un error desconocido.")
              exitKey()
              sys.exit()
              
    doSave = input("Desea guardar su puntaje? Y/N: ").lower()
    
    # High Score saving logic
    
    if doSave == "y":
        if isDebugEnabled==True and env_ultraDebug==True:
            score=int(input("DEBUG: Type score to save: "))
        print("Guardando...")
        time.sleep(2)
        try:
            with open("highscores.json", "r", encoding = "utf-8") as hsfile:
                all_scores = json.load(hsfile)
        except Exception as e:
            print(e)
            print("Algo salio mal en el guardado. Error: HSWF3")
            input("Presione una tecla para salir... ")
            sys.exit()
        if name not in all_scores or score > int(all_scores[name]):
            all_scores[name] = score
            print("Nuevo record detectado!")
        else:
            print("No has superado tu record...")
        sorted_scores = dict(sorted(all_scores.items(), key=lambda item: int(item[1]), reverse=True))
        try:
            if isDebugEnabled == True:
                print("DEBUG: Writing information to highscores.json...")
            with open("highscores.json", "w", encoding = "utf-8") as hsfile:
                json.dump(sorted_scores, hsfile, indent = 4)
        except Exception as e:
            print(e)
            print("Algo salio mal en el guardado. Error: HSWF3")
            input("Presione una tecla para salir...")
            sys.exit()
    else:
        print("Su puntaje no sera guardado.")
        
    print("Iniciando...")
    
    time.sleep(2)
    
    onMain = 1
    
    # Main save/load data loop
    
    while onMain == 1:
        clear_screen()
        main_screen()
        print(" ")
        menuSel = int(input("Seleccione una opcion: "))
        if menuSel == 1:
            makeSave = str(input("Desea crear una nueva partida? Esto sobreescribira cualquier partida existente! Y/N ").lower())
            if makeSave == "y":
                clear_screen()
                try:
                    with open("save.json", "w", encoding = "utf-8") as saveFile:
                        if isDebugEnabled == True:
                            print("DEBUG: save.json opened")
                        if isDebugEnabled == True and env_ultraDebug==True:
                            try:
                                money = int(input("DESARROLLADOR: Introduzca dinero. "))
                                busesS = int(input("DESARROLLADOR: Introduzca cantidad de buses pequeños. "))
                                busesM = int(input("DESARROLLADOR: Introduzca cantidad de buses medianos. "))
                                busesL = int(input("DESARROLLADOR: Introduzca cantidad de buses largos. "))
                                availableTurns = int(input("DESARROLLADOR: Introduzca turnos disponibles. "))
                                seleccion = int(input("DESARROLLADOR: Introduzca dificultad (1, 2, 3, 4): "))
                                currentDiff = diffList.get(seleccion)
                                initialTurns = diffTurnList.get(seleccion)
                                versionIndex=int(input("DESARROLLADOR: Introduzca version de guardado. "))
                                
                            except TypeError:
                                print("Se introdujo un tipo de datos incorrecto.")
                                exitKey()
                                sys.exit()
                        else:
                                clear_screen()
                                print("En toda dificultad, empezaras siempre con 10000 Pepos.")
                                time.sleep(2)
                                print("Selecciona una dificultad: ")
                                print("1: Facil: 60 turnos (Recomendado para empezar)")
                                print("2: Estandar: 35 turnos (Ideal para partidas normales)")
                                print("3: Dificil: 20 turnos (Para los que buscan un reto)")
                                print("4: Sin Fin (No hay turnos)")
                                seleccion = int(input("Seleccion: "))
                                try:
                                    if seleccion == 1:
                                        print("Dificultad facil escogida.")
                                        print("Guardando...")
                                        time.sleep(2)
                                        availableTurns = diffTurnList.get(seleccion)
                                        initialTurns = diffTurnList.get(seleccion)
                                        currentDiff = diffList.get(seleccion)
                                        money = 10000
                                        score = 0
                                        busesS = 0
                                        busesM = 0
                                        busesL = 0
                                        isInfiniteMode = False
                                        versionIndex=1
                                    elif seleccion == 2:
                                        print("Dificultad estandar escogida.")
                                        print("Guardando...")
                                        time.sleep(2)
                                        availableTurns = diffTurnList.get(seleccion)
                                        initialTurns = diffTurnList.get(seleccion)
                                        currentDiff = diffList.get(seleccion)
                                        money = 10000
                                        score = 0
                                        busesS = 0
                                        busesM = 0
                                        busesL = 0
                                        isInfiniteMode = False
                                        versionIndex=1
                                    elif seleccion == 3:
                                        print("Dificultad dificil escogida.")
                                        print("Guardando...")
                                        time.sleep(2)
                                        availableTurns = diffTurnList.get(seleccion)
                                        initialTurns = diffTurnList.get(seleccion)
                                        currentDiff = diffList.get(seleccion)
                                        money = 10000
                                        score = 0
                                        busesS = 0
                                        busesM = 0
                                        busesL = 0
                                        isInfiniteMode = False
                                        versionIndex=1
                                    elif seleccion == 4:
                                        print("Modo infinito seleccionado.")
                                        print("Guardando...")
                                        time.sleep(2)
                                        availableTurns = diffTurnList.get(seleccion)
                                        initialTurns = diffTurnList.get(seleccion)
                                        currentDiff = diffList.get(seleccion)
                                        money = 10000
                                        score = 0
                                        busesS = 0
                                        busesM = 0
                                        busesL = 0
                                        isInfiniteMode = True
                                        versionIndex=1
                                except TypeError:
                                    print("No seleccionaste una opcion valida.")
                                    exitKey(should_exit=0)
    
                        # Stores save data, ready to save in save.json.
                        saveData[name] = seleccion, availableTurns, initialTurns, currentDiff, money, busesS, busesM, busesL, isInfiniteMode, versionIndex
                        json.dump(saveData, saveFile, indent = 4)
    
                        if isDebugEnabled == True:
                            print("DEBUG: Data saved succesfully in save.json.")
    
                        print("Se creo el guardado!")
                        exitKey(should_exit=0)
    
                except json.JSONDecodeError:
                    print("El archivo esta corrupto o ha sido modificado. Error SFME4")
    
                except Exception as e:
                    print(e)
                    print("Algo salio mal creando el guardado. Error SFME5")
                    input("Presione cualquier tecla para salir...")
                    sys.exit()
    
        elif menuSel == 2:
            clear_screen()
            print("Se cargara un archivo de guardado.")
            print("Se cargara desde la carpeta donde hayas puesto el script.")
            print("Si no existe, por favor crea una seleccionando la opcion 1.")
            print(" ")
    
            doLoadSave = str(input("Desea cargar el guardado? Y/N: "))
    
            # Save load loop
            if doLoadSave == "y":
                print("Cargando guardado...")
                time.sleep(2)
                try:
                    if isDebugEnabled == True:
                        print("DEBUG: Trying to read save.json...")
    
                    with open("save.json", "r", encoding = "utf-8") as saveFile:
                        saveData = json.load(saveFile)
                        print(f"DEBUG: Data found on save.json: {saveData}")
                        print("Guardado cargado!")
                        exitKey(should_exit=0)
                        onMain = 0
                        ingame = 1
    
                except FileNotFoundError:
                    print("No se pudo encontrar un guardado. Por favor crea uno usando la opcion 1. Error SFLE5")
                    exitKey()
                    sys.exit()
    
                except json.JSONDecodeError as e:
                    print("El guardado esta corrupto o dañado. Error SFCE6")
                    print(f"Detalles: {e}")
                    exitKey()
                    sys.exit()
    
                except PermissionError:
                    print("Permiso denegado. No se puede leer el guardado. Intenta iniciar en Administrador. Error SVPE7")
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
                    "Se detecto un guardado modificado, contiene datos ilegales o esta corrupto."
                )
    
                print("Se detecto que esta en modo desarrollador.")
    
                time.sleep(2)
    
                loadCorruptSave = str(
                    input("Esta seguro que desea iniciar este guardado? Y/N: ")
                )
                if loadCorruptSave == "y":
                    pass
    
                else:
                    print(
                        "No se cargara el guardado. Por favor borra el guardado y/o sobreescribelo con uno original. Error STFE"
                    )
    
                    exitKey()
    
                    sys.exit()
    
            print(
                "El archivo esta corrupto o no es un guardado propio. Error SUME0"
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
                "Se detecto un guardado modificado, contiene datos ilegales o esta corrupto."
            )
    
            print("Se detecto que esta en modo desarrollador.")
            time.sleep(2)
    
            loadCorruptSave = str(
                input("Esta seguro que desea iniciar este guardado? Y/N: ")
            )
            if loadCorruptSave == "y":
                pass
    
            else:
    
                print(
                    "No se cargara el guardado. Por favor borra el guardado y/o sobreescribelo con uno original. Error STFE"
                )
    
                exitKey()
    
                sys.exit()
    
        else:
    
            print("El archivo esta corrupto o modificado. Error SFTE")
    
            exitKey()
    
            sys.exit()
    
        money = user_data[4]
    
        busesS = user_data[5]
    
        busesM = user_data[6]
    
        busesL = user_data[7]
    
        isInfiniteMode = user_data[8]
        
        storedVersionIndex = user_data[9]
        
        if storedVersionIndex<versionIndex:
            print("Este es un guardado viejo. Tienes que migrarlo para continuar.")
            migrateSave=str(input("Migrar guardado? Y/N "))
            if migrateSave=="y":
                try:
                    with open("save.json", "w", encoding = "utf-8") as saveFile:
                        if isDebugEnabled==True:
                            print("DEBUG: save.json opened.")
                        saveData[name] = seleccion, availableTurns, initialTurns, currentDiff, money, busesS, busesM, busesL, isInfiniteMode, versionIndex
                        json.dump(saveData, saveFile, indent = 4)
                        print("Se ha migrado el guardado. Reinicia el juego.")
                        exitKey()
                        sys.exit()
                except Exception as e:
                      print("Ocurrio un error desconocido.")
                      exitKey()
                      sys.exit()
            else:
                print("No se puede seguir si no se migra el guardado a una version actual. Error SWNM01")  
                exitKey()
                sys.exit()
        elif storedVersionIndex>versionIndex:
            print("No se pueden usar guardados mas recientes en versiones antiguas. Error SITR01")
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
            
        print("MENU PRINCIPAL")
        
        print(f"DIFICULTAD: {currentDiff}")
        
        if isDebugEnabled==True:
            print("DEBUG Mode: active")
        else:
            pass
            
        print(f"TURNOS DISPONIBLES: {availableTurns}/{initialTurns}")
        
        print(f"Ganancia hoy: {totalProfit}")

        print(f"Mantenimiento hoy: {totalMaintenance}")

        print(f"Saldo: {money}")
        
        print("")
        
        print("OPCIONES")
        
        print("1. Mi flota")
        
        print("2. Catalogo")
        
        print("3. Pruebas (DEBUG Necesario)")
    
        print("4. Guardar y salir")
        
        try:
            continueOption = int(input("Introduce tu opcion: "))
        except TypeError:
            pass
        except Exception as e:
            print(e)
            print("Error desconocido. Introdujiste correctamente tu opcion?")
            exitKey(should_exit=0)
    
        clear_screen()
        
        if continueOption == 1:
            # Shows bus information
            print(f"Buses totales: {buses}")
            print(f"Buses pequeños: {busesS}")
            print(f"Buses medianos: {busesM}")
            print(f"Buses largos: {busesL}")
            print(f"Ganancia este turno: {totalProfit}")
            print(f"Mantenimiento este turno: -{totalMaintenance}")
            print(f"Saldo: {money}")
            print("")
            print("1. Vender 1 bus pequeño: +$1000")
            print("2. Vender 1 bus mediano: +$3000")
            print("3. Vender 1 bus grande: +$5000")
            print("4. Atras")

            busMenuOption = int(input("Selecciona una opcion: "))

            if busMenuOption == 1 and busesS > 0:
                money += 1000
                busesS -= 1
                applyChanges = True
                print("Has vendido un bus pequeño!")
                exitKey(should_exit=0)
            elif busMenuOption == 2 and busesM > 0:
                money += 3000
                busesM -= 1
                applyChanges = True
                print("Has vendido un bus mediano!")
                exitKey(should_exit=0)
            elif busMenuOption == 3 and busesL > 0:
                money += 5000
                busesL -= 1
                applyChanges = True
                print("Has vendido un bus grande!")
                exitKey(should_exit=0)
            elif busMenuOption == 4:
                pass
            else:
                print("Opcion invalida.")
                exitKey(should_exit=0)

        elif continueOption == 2:
            print("1. Bus pequeño (50 personas): $2000")
            print("2. Bus mediano (80 personas): $5000")
            print("3. Bus grande (100 personas): $10000")
            print("4. Atras")
            
            buyMenuOption=int(input("Selecciona una opcion:"))
            
            if buyMenuOption==1 and (money==costoS or money>=costoS):
                money-=costoS
                availableTurns-=1
                busesS+=1
                applyChanges=True
                print("Has adquirido un bus pequeño!")
                exitKey(should_exit=0)
            elif buyMenuOption==1 and (money<costoS):
                print("No tienes suficiente dinero!")
                exitKey(should_exit=0)
            elif buyMenuOption==2 and (money==costoM or money>=costoM):
                money-=costoM
                availableTurns-=1
                busesM+=1
                applyChanges=True
                print("Has adquirido un bus mediano!")
                exitKey(should_exit=0)
            elif buyMenuOption==2 and money<costoM:
                print("No tienes suficiente dinero!")
                exitKey(should_exit=0)
            elif buyMenuOption==3 and (money==costoL or money>=costoL):
                money -= costoL
                availableTurns-=1
                busesL += 1
                applyChanges=True
                print("Has adquirido un bus grande!")
                exitKey(should_exit=0)
            elif buyMenuOption==3 and money<costoL:
                print("No tienes suficiente dinero!")
                exitKey(should_exit=0)
            elif buyMenuOption==4:
                pass
            else:
                pass

        elif continueOption == 3:
            clear_screen()
            if isDebugEnabled==False:
                print("No tienes activado el modo Debug. Activalo para usar este menu.")
                exitKey(should_exit=0)
                
            elif isDebugEnabled==True and env_ultraDebug==False:
                print("Buen intento, eso no bastara. Una ultima llave has de encontrar y con eso el menu desbloquearas.")
                exitKey(should_exit=0)
                
            elif isDebugEnabled==True and env_ultraDebug==True:
                print("MENU DE PRUEBAS: MODO DEBUG")
                print("")
                print("1. Añadir dinero")
                print("")
                print("2. Añadir buses (pequeños)")
                print("")
                print("3. Añadir buses (medianos)")
                print("")
                print("4. Añadir buses (grandes)")
                print("")
                print("5. Salir")
                debugMenuSeleccion=int(input(">").strip())
                if debugMenuSeleccion==1:
                    debugAddMoney=int(input("Introduce cantidad: "))
                    money+=debugAddMoney
                elif debugMenuSeleccion==2:
                    debugAddBuses=int(input("Introduce cantidad de buses pequeños: "))
                    busesS+=debugAddBuses
                elif debugMenuSeleccion==3:
                    debugAddBuses=int(input("Introduce cantidad de buses medianos: "))
                    busesM+=debugAddBuses
                elif debugMenuSeleccion==4:
                    debugAddBuses=int(input("Introduce cantidad de buses grandes: "))
                    busesL+=debugAddBuses
                elif debugMenuSeleccion==5:
                    pass

        elif continueOption == 4:
            clear_screen()
            makeSave = str(input("Estas seguro de que quieres salir? Y/N: ").lower())
            if makeSave == "y":
                print("Guardando...")
                time.sleep(2)
                try:
                    with open("save.json", "w", encoding = "utf-8") as saveFile:
                        if isDebugEnabled==True:
                            print("DEBUG: save.json opened.")
                        saveData[name] = seleccion, availableTurns, initialTurns, currentDiff, money, busesS, busesM, busesL, isInfiniteMode, versionIndex, score
                        json.dump(saveData, saveFile, indent = 4)
                        print("Guardado!")
                        exitKey()
                        sys.exit()
                except Exception as e:
                    print(e)
                    print("Un error ha ocurrido.")
                    exitKey()
                    sys.exit()
           
        else:
            pass