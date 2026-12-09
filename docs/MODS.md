# SUPPORT THE PROJECT
**If you are doing forks or mods, please support our project by giving us credit. Thanks!**

# THIS GUIDE MAY BE OUTDATED
**This guide may be outdated. Please check the wiki for up-to-date information and documentation, available in the project page.**

# 🎨 Mods in the game
Welcome to this guide where we'll teach you how mods work, how to install them and how to make mods for the game.
**We are not responsible for any damage or harm that may occur when executing mods.**
**PLEASE get your mods from a trusted source.**
**`v0.1.8-alpha` and older builds do not support mods. Mod support is featured since `v0.1.9-alpha`.**

## 📝 Getting Started
You'll have to compile the game to enable mod support.
**v0.2.0a and above:**
By default, if a mod is detected, the mod option will be shown in the main menu. This behaviour can be changed modifying `LOAD_MOD_DIRECTLY`.
**v0.1.9-alpha and below:**
The mod will skip the main menu, loading directly.

## ⬇️ Installing mods
To install mods, you must get them from a trusted source. Once you get them, follow these steps:
1. Go to your game folder.
2. Make a new folder named `mods` (case-sensitive).
3. Inside the mods folder, create a text file and rename it to `__init__.py`. Make sure there's no .txt at the end of the file.
4. Move your mod (has to be named `mod.py`) inside the mods folder.
5. Run the game, and you'll see an extra option to run the mod. **The game loads whatever is inside the mod, so be careful where you get your mods.**

## 🛠️ Creating mods
It's very easy to make mods by your own if you know what you're doing. We only provide the basic steps to prepare your mod project.

1. Grab the source code of the game (explained in the building guide).
2. Inside the folder of the cloned repository, open `config.py`, and set `ENABLE_MODS` to `True`. This will enable mod support. Save changes and close.
3. Create a folder named `mods`, and create an empty file inside that same folder named `__init__.py`.
4. Inside the `mods` folder, create another file named `mod.py`. This will be your mod file.

## 🏗️ Basic structure

Your mod must match the following structure:

`Declare your dependencies here.`

`def play(): # This is where your main program will run. Add your main code here.`

The main script will search for the `play()` function and run it. Anything that's outside the `play()` function will not run. If it doesn't find `play()`, it will not run and the game will crash.

## 🔧 Troubleshooting

If your mod doesn't load or gives an error, be sure that `ENABLE_MODS` is set to `True` in `config.py`, add your main mod code inside the `play()` function mentioned earlier, that the mod its inside the `mods` folder and you made the blank `__init__.py` file inside the `mods` folder. Without these, the mod will not work or directly not be detected.