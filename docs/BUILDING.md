# SUPPORT THE PROJECT
**If you are doing forks or mods, please support our project by giving us credit. Thanks!**

# THIS GUIDE MAY BE OUTDATED
**This guide may be outdated. Please check the wiki for up-to-date information and documentation, now available on the project page.**

# 🔨 BUILDING THE SOURCE CODE

Welcome to this quick guide where you will learn how to compile the game from the source code.

**We only provide instructions for Windows and Linux building. macOS will not have an official guide.**

# 📦 Dependencies
To compile the game, you will need:
- Python 3 in its latest version
- Pyinstaller

# 📲 Getting the source code

## Standard way

**Pre-requisites:**

- Git installed and up-to-date (You can get it [here](https://www.git-scm.com))

Now follow these steps:

1. Open a terminal and type `git clone https://github.com/VirtualStorm2026/TransportMan-CLI.git`.
2. Proceed with the compiling steps below.

If you want to update the source code, follow the instructions below.

## Beginners

If you don't know how to use Git, follow these steps:

1. Go to the project's main page
2. Click on the green `Code` button and select `Download ZIP`.
3. Extract the content in a folder, and proceed with the compiling steps below.

**This is not recommended for long-term use, mods and forks development. Instead, please use the standard way.**

# 🔃 Updating the source code

## Standard way

**⚠️ If you are modifying the game code, before updating please check first if there are any new updates using `git fetch` and a backkup of your work. Updating could overwrite your saved work!**

1. Go into the project folder, and open a terminal.
2. Pull the updates using `git pull` and you'll be done.

## Beginners

**This is not recommended for long-term use, mods and forks development. Instead, please use the standard way.**
**⚠️ If you are modifying the game code, before updating please have a backup of your work. Updating could overwrite your saved work!**

1. Go to the project page.
2. Click on the green `Code` button and select `Download ZIP`.
3. Extract the content in the project folder, and overwrite  all, then you'll be done.

# 🛠️ Compiling the code

## 🪟 Windows

Follow these steps to compile:

1. Go inside the folder of the cloned repository.
2. Open a command prompt window and create your virtual environment using `python -m venv .venv`.
3. Initialize the virtual environment using `.venv\Scripts\activate.bat`.
4. Install `pyinstaller` using `pip install -U pyinstaller`.
5. Now compile the project using `pyinstaller --onefile manager.py`.
5. Wait until the process finishes and then you'll be done. The result will be in the newly created `dist` folder.

## 🐧 Linux

Follow these steps to compile:
1. Go inside the folder of the cloned repository.
2. Open a terminal inside that folder and create your virtual environment using `python3 -m venv .venv`.
3. Initialize your virtual environment using `source .venv/bin/activate`.
4. Install `pyinstaller` using `pip install -U pyinstaller`.
4. Now compile the project using `pyinstaller --onefile --terminal manager.py`.
5. Wait until the process finishes and then you'll be done. The result will be in the newly created `dist` folder.

## 🍎 macOS

Unfortunately, for Mac users, we cannot provide a detailed guide for the moment.

# ⚙️ Configuration

Since v0.1.9, a configuration file (`config.py`) will come with the source code. It contains configuration variables that you can use to enable/disable certain features. Here we'll explain you the use of each one.

`REGISTERED_VERSION`: This stores the saved version of the game. Must match `version.txt`.

`ENABLE_DEBUG`: Enables basic debug features.

`ENABLE_UDEBUG`: Enables advanced debugging features: Custom currency saving and variable modifications.

`ENABLE_MODS`: Enables mod support. This by its own does nothing. You can get or make your mods, and follow the steps of [this](docs/MODS.md) guide for a basic introduction.

`LOAD_MOD_DIRECTLY`: If enabled, it will skip the main menu entirely and load the mod directly. **This is not recommended and should be used only for testing.** This by its own does nothing. You can get or make your mods, and follow the steps of [this](docs/MODS.md) guide for a basic introduction.

`COLORS`: There are some stored colors. These are unused, but you can use them in your mods.

# 🔧 Troubleshooting

This is a basic troubleshooting guide which covers some common errors that could happen.

## pyinstaller: command not found

This means you haven't installed Pyinstaller yet. Do so by running `pip install -U pyinstaller` inside your virtual environment.

## pip: command not found

This means you haven't either installed Python or your installation is broken. Download a fresh copy from here: www.python.org and update `pip` running `python -m pip install --upgrade pip` if you are on Windows or `python3 -m pip install --upgrade pip` if you are on macOS/Linux.

## externally-managed-environment

This problem mostly happens in Linux and macOS systems when trying to install dependencies via pip. This occurs because you have not created and/or initialized your virtual environment. Follow the steps above to create and initialize your virtual environment.
