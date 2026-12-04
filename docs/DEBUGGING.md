# Debug features

## Introduction

TransportMan-CLI has two optional debug levels. Releases by default have debugging features by default, as they are disabled by default and are intended for development and testing, not regular gameplay. Debug options can display internal information and change game data, so use them carefully and keep a backup of your save files.

## DEBUG

`ENABLE_DEBUG` turns on the basic debug mode. It displays diagnostic information while the game runs, including the selected player name, language, and difficulty, as well as messages related to reading and writing save and high-score files. When active, the game also marks the main menu with `DEBUG Mode: active`.

This setting alone does not unlock the test tools. Selecting option 3 in the game menu while UDEBUG is off displays a message that the menu is still locked.

## UDEBUG (ULTRA DEBUG)

`ENABLE_UDEBUG` enables the advanced test tools, but it does not activate them by itself: `ENABLE_DEBUG` must also be enabled and the debug login must succeed.

UDEBUG unlocks the in-game test menu. It can add money or buses during a game. When creating a new save, it also allows you to enter starting money, bus counts, available turns, difficulty, and save version. When saving a high score, it allows you to enter the score manually.

These controls can produce unusual game states or affect saved data. Use a disposable save when testing.

## How to enable debug mode

1. Get the game source code and open `config.py`.
2. Set `ENABLE_DEBUG=True` to enable basic debug mode.
3. To enable the advanced tools as well, set `ENABLE_UDEBUG=True`. Leave it `False` for basic debug mode only. UDEBUG requires `ENABLE_DEBUG=True`.
4. Start the game and enter a debug name. The recognized names may change between versions.
5. When prompted, enter the password configured by `PASSWORD` in `config.py`. Debug mode is enabled only when the name is recognized, `ENABLE_DEBUG` is `True`, and the password matches.

The settings are read when the game starts. If you are using a compiled executable, rebuild it after changing `config.py`, following [the building guide](docs/BUILDING.md). When running from source, launch the game again for the updated settings to take effect.