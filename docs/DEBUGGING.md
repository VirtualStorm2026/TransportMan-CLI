# THIS GUIDE MAY BE OUTDATED
**This guide may be outdated. Please check the wiki for up-to-date information and documentation, now available on the project page.**

# 🪲 Debug features

**v0.1.8-alpha and older builds use the Legacy Debug System, covered below. Please check first which version you are working with, checking version.txt.**

## 👋 Introduction

TransportMan-CLI has various debugging systems. Releases by default have debugging features disabled, as they are intended for development and testing, not regular gameplay. Debug options can display internal information and change game data, so use them carefully and keep a backup of your save files.

# Upgraded Debug System (v0.2.0-alpha and newer builds)

Upgraded Debug System will be an experimental revision of the debug system, which will be introduced in v0.2.0a. It will be a more secure debugging system.

If you are using the source code, you can try this system now:

1. Update the source code (explained on the [building guide](BUILDING.md))
2. Go to `config.py`
3. Set `ENABLE_EXPERIMENTAL_UDS` to `True`

This will enable the UDS system and you'll be able to try the new debugging features.

# Secure Debug System (v0.1.9-alpha and newer builds)

Secure Debug System is a new system introduced in v0.1.9-alpha. It upgrades the old debugging system adding new and more advanced features, and a more secure way to turn it on to avoid accidentally enabling it.

## SDS v1.5

SDS v1.5 will be the next version of the Secure Debug System, which will be introduced on v0.2.0a. It will feature the Debug Key, an additional security method to enable debug features.

## SDS v1 Features

### 🪲 DEBUG

`ENABLE_DEBUG` turns on the basic debug mode. It displays diagnostic information while the game runs, including the selected player name, language, and difficulty, as well as messages related to reading and writing save and high-score files. When active, the game also marks the main menu with `DEBUG Mode: active`.

This setting alone does not unlock the test tools. Selecting option 3 in the game menu while UDEBUG is off displays a message that the menu is still locked.

### 🐞 UDEBUG (ULTRA DEBUG)

`ENABLE_UDEBUG` enables the advanced test tools, but it does not activate them by itself: `ENABLE_DEBUG` must also be enabled and the debug login must succeed.

UDEBUG unlocks the in-game test menu. It can add money or buses during a game. When creating a new save, it also allows you to enter starting money, bus counts, available turns, difficulty, and save version. When saving a high score, it allows you to enter the score manually.

These controls can produce unusual game states or affect saved data. Use a disposable save when testing.

### 📃 How to enable debug mode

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

# Quick Summary

| Debug System | First version | Latest version | Supported? |
| :---: | :---: | :---: | :--- |
| Upgraded Debug System v1 | `v0.2.0a` | `v0.2.0a` | ✅ Will be added in experimental stage on v0.2.0a |
| Secure Debug System v1.5 | `v0.2.0a` | `v0.2.0a` | ✅ New version tha will be added on v0.2.0a |
| Secure Debug System v1 | `v0.1.9-alpha` | `v0.1.9-alpha` | ⚠️ Will be replaced by v1.5 on v0.2.0a |
| Legacy Debug System v1 | `development dev_0.1.1-alpha` | `v0.1.8-alpha` | ❌ Deprecated |