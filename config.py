REGISTERED_VERSION="registeredVersion=v0.2.0a_codenameOVERHAUL" # Must match with version.txt so the game can run. If this is not the same as the version in version.txt, the game will not run. This is to prevent tampering with the game files.
ENABLE_DEBUG=False # Enable debug features. Default: False. Enable this to access debug features. It only supports information display. WARNING: This may cause unexpected behavior and may break the game. Only enable this if you know what you're doing.
ENABLE_UDEBUG=False # Default: False. Enables debug features that are not meant to be used by the public. Supports currency and item management. WARNING: This may cause unexpected behavior and may break the game. Only enable this if you know what you're doing.
DEFAULT_LANGUAGE=None # Options: None, "es", "en". Default: None. This  will make the game start in the selected language without asking for a language selection. If set to None, the game will ask for a language selection.
ENABLE_MODS=False # Enable mod support (experimental, default: False). WARNING: Mods can be dangerous and may contain malicious code. Only enable this if you trust the mod source.
LOAD_MOD_DIRECTLY=False # Default: False. If set to True, the game will load the mod directly without asking for confirmation. WARNING: This may cause unexpected behavior and may break the game. Only enable this if you know what you're doing.
PASSWORD="BUDG3TC4TS" # Password for debug features. Default for v0.2.0a: "BUDG3TC4TS". Insert password when prompted to access debug features.

# Systems that the current version uses.

DEBUG_SYSTEM="UDSv1" # Check the documentation to know more about this system.
VERSION_SYSTEM="UVFv2" # Check the documentation to know more about this system.

# Colors (unused)
RED="\033[31m"
GREEN="\033[32m"
YELLOW="\033[33m"
BLUE="\033[34m"
RESET="\033[0m"