# 🚌 TransportMan-CLI
A simple, Python-based command line game about managing a public transport business.

# 👋 Introduction
Transport Manager CLI is a simple Python-based game where you manage your own public transport company. Buy, rent and sell buses, manage your money, among other mechanics. It's very simple to play.

# ⬇️ How do I install it?
## 📦 Dependencies
To run the game, you will need these in order to play:

- Python 3 (preferably the latest version. You can get it from [here](https://www.python.org).)

## 📲 Installation
1. Get the latest or stable version from the releases for your operative system.

2. Extract the compressed file inside it's own folder.

3. Run the game:
   ### Windows
   Open `manager.exe`.
   ### Linux
   Open `manager`, or, if available, use the `.desktop` file.

4. Enjoy!

# ⚠️ Development Stage
**The game it's in a very early development stage.** Functions that currently work are:
- High Score system
- Save data system
- Debug functions
- Main menu
- Basic mechanics
- Basic error handling
- Configuration options
- Language selection
- Economy functions
- Mod support

# 📃 Additional information

## 📦 Compiled executables
Currently, we are experimenting with compiled executables to make the game more accessible for everyone. We are testing Windows executables and Linux binaries. macOS will not have official builds.

## 🛠️ Development branch
When the project reaches a complete and stable 1.0 version, development builds will be moved to a separate branch, to avoid confusion and interference with the stable releases.

# ⚒️ Building the game
We now offer a simple guide for Windows and Linux to build the game from the source code. You can do so following [this](docs/BUILDING.md) guide.

# 🎨 Mod support
Starting v0.1.9-alpha, mod support will be added. To get started on installing/making mods, please follow [this](docs/MODS.md) guide.

# 🪲 Debug features
Starting v0.1.9-alpha, debug features have been completely replaced by a new system. You must enable debug features by compiling the game using the building guide [here](docs/BUILDING.md), and follow some steps:
1. Enable debug features modifying `config.py`. You can either enable basic debug or UDebug.
2. In the same `config.py`, get the password to enable debug features. This may vary depending on the game version.
3. Get a debug name to use and type it when prompted. Debug names may vary depending on the game version, and you'll be done.

For details on what each mode does and how to enable it, see the [debugging guide](docs/DEBUGGING.md).

# 🗒️ Notes

Code optimization can be bad, big quantity of lines not being commented properly, and some stuff can break constantly.

Currently, we are testing compiled Windows executables (`.exe`) and Linux binaries. These executables are not tested in depth, so if something goes wrong, please submit an issue and we'll look into it.

Mod support is pretty basic, and it has not been tested in depth.

There can be constant changes in the source code due to the development stage. Please be sure to have the code up-to-date if building or running the game from the source code.

In case someone is asking, no, absolutely nothing of this project is made with AI.

# Credits
[VirtualStorm1001](https://www.github.com/VirtualStorm2026): Creator and developer.
