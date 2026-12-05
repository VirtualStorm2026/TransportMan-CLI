# 🪲 Debug features

**Since v0.1.9-alpha, debug features have been replaced by a new system, the Secure Debugging System, covered by this guide. v0.1.8-alpha and older builds are covered below. Please check first which version you are working with, checking version.txt.**

## 👋 Introduction

TransportMan-CLI has two optional debug levels. Releases by default have debugging features by default, as they are disabled by default and are intended for development and testing, not regular gameplay. Debug options can display internal information and change game data, so use them carefully and keep a backup of your save files.

## 🪲 DEBUG

`ENABLE_DEBUG` turns on the basic debug mode. It displays diagnostic information while the game runs, including the selected player name, language, and difficulty, as well as messages related to reading and writing save and high-score files. When active, the game also marks the main menu with `DEBUG Mode: active`.

This setting alone does not unlock the test tools. Selecting option 3 in the game menu while UDEBUG is off displays a message that the menu is still locked.

## 🐞 UDEBUG (ULTRA DEBUG)

`ENABLE_UDEBUG` enables the advanced test tools, but it does not activate them by itself: `ENABLE_DEBUG` must also be enabled and the debug login must succeed.

UDEBUG unlocks the in-game test menu. It can add money or buses during a game. When creating a new save, it also allows you to enter starting money, bus counts, available turns, difficulty, and save version. When saving a high score, it allows you to enter the score manually.

These controls can produce unusual game states or affect saved data. Use a disposable save when testing.

## 📃 How to enable debug mode

1. Get the game source code and open `config.py`.
2. Set `ENABLE_DEBUG=True` to enable basic debug mode.
3. To enable the advanced tools as well, set `ENABLE_UDEBUG=True`. Leave it `False` for basic debug mode only. UDEBUG requires `ENABLE_DEBUG=True`.
4. Start the game and enter a debug name. The recognized names may change between versions.
5. When prompted, enter the password configured by `PASSWORD` in `config.py`. Debug mode is enabled only when the name is recognized, `ENABLE_DEBUG` is `True`, and the password matches.

The settings are read when the game starts. If you are using a compiled executable, rebuild it after changing `config.py`, following [the building guide](docs/BUILDING.md). When running from source, launch the game again for the updated settings to take effect.

# ❌ Legacy Debug System (v0.1.8-alpha and older builds)

The Legacy Debug System was a basic debugging system featured in v0.1.8-alpha and older builds, and it has been deprecated, replaced by the Secure Debugging System. The Legacy Debug System required valid debug names that could change depending on every version, and inserting valid debug names would enable debug features on the game. This system was deprecated for how basic it was.

## List of debug names

Every version can have different valid debug names, and we compiled all into a list. Check your `version.txt` file to see which version you currently have, and pick a name depending on your version:

## v0.1.8-alpha (last version with LDS)
- `rvldev-08`
- `insider08`
- `checkin`

## v0.1.7-alpha to development dev_0.1.1-alpha
- `rvldev-03`
- `businessman`
- `managerdev`

## Development Build v0.1-alpha
- `RVLDEV`
- `rvldev-02`
- `System`
