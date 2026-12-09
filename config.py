REGISTERED_VERSION="v0.2.0a" # Must match with version.txt so the game can run. If this is not the same as the version in version.txt, the game will not run. This is to prevent tampering with the game files.
ENABLE_DEBUG=False # Enable debug features. Default: False. Enable this to access debug features. It only supports information display. WARNING: This may cause unexpected behavior and may break the game. Only enable this if you know what you're doing.
ENABLE_UDEBUG=False # Default: False. Enables debug features that are not meant to be used by the public. Supports currency and item management. WARNING: This may cause unexpected behavior and may break the game. Only enable this if you know what you're doing.
DEFAULT_LANGUAGE=None # Options: None, "es", "en". Default: None. This  will make the game start in the selected language without asking for a language selection. If set to None, the game will ask for a language selection.
ENABLE_MODS=False # Enable mod support (experimental, default: False). WARNING: Mods can be dangerous and may contain malicious code. Only enable this if you trust the mod source.
LOAD_MOD_DIRECTLY=False # Default: False. If set to True, the game will load the mod directly without asking for confirmation. WARNING: This may cause unexpected behavior and may break the game. Only enable this if you know what you're doing.
PASSWORD="BUDG3TC4TS" # Password for debug features. Default for v0.2.0a: "BUDG3TC4TS". Insert password when prompted to access debug features.

# Game load order:
# 1. Mods (if ENABLE_MODS is True and LOAD_MOD_DIRECTLY is True)
# 2. Languages (if ENABLE_MODS is False or LOAD_MOD_DIRECTLY is False
# 3. If none is present, run the game instead without any language or mod.

# Mods and languages are not required to run. They are simply optional features that can be used to enhance the game experience. If no mods or languages are present, the game will run without any additional features.

# Debug and Integrity checking systems that the current version uses.

DEBUG_SYSTEM="SDSv2" # Check the documentation to know more about this system.
VERSION_SYSTEM="UVFv1.5" # Check the documentation to know more about this system.

# Experimental features that are not meant to be used by the public. These features are still in development and may cause unexpected behavior and may break the game. Only enable this if you know what you're doing.

ENABLE_EXPERIMENTAL_UDS=False # Enables the new experimental Upgraded Debug System.
UDS_VERSION="UDSv1" # Sets which version of UDS the program uses.

# Colors (unused)
RED="\033[31m"
GREEN="\033[32m"
YELLOW="\033[33m"
BLUE="\033[34m"
RESET="\033[0m"