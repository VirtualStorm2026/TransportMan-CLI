# THIS GUIDE MAY BE OUTDATED
**This guide may be outdated. Please check the wiki, which contains up-to-date information and documentation. Now available in the project page.**

# Version Checking

# 👋 Introduction

TransportMan-CLI uses a system called "Version Checking" to verify the integrity and version of the game, to be sure it runs smoothly, and the version comes with its corresponding features. Currently, we use the Upgraded Version Functions system, instead of the deprecated Basic Version Checking.

# Upgraded Version Functions (Present in v0.1.9-alpha and newer builds)
Upgraded Version Functions (UVF) is the newest system and currently used on TransportMan-CLI. It's a better version and an upgrade from the original Basic Version Checking. UVF features file presence checking, and version checking.

## UVF v1.5
Starting v0.2.0a, UVF v1.5 will be the new version of UVF.

### Features
- Key validation as integrity check. 
- All the same features has UVF v1.

## UVF v1
UVF v1 is the first release of UVF, introduced in v0.1.9-alpha.

### Features
- It checks for the presence of the version file and the version number in the file. If the version file is missing or the version number does not match, the game will not run.
- It checks for the existence of the `LICENSE` file. If it doesn't exist, the game will not run.

# Basic Version Checking (deprecated, used in v0.1.8-alpha and older builds)
Basic Version Checking (BVC) was the old system for version checking on v0.1.8 and older builds. It's a basic version, which doesn't support integrity checks and key validations.

## BVC v1.5
Introduced on `LBC_0.1.6-alpha`.

### Features
- Checks for the `version.txt` file existence and any mismatch of versions. If there's a version mismatch or the file is missing, the game will not run.
- Checks for the `LICENSE` file existence to run.

## BVC v1
Introduced on `VSC_0.1.4-alpha`.

### Features
- Checks for the `version.txt` file existence to run.
- Checks or the `LICENSE` file existence to run.

## BVC v0.5
Introduced on `development dev_0.1.1-alpha`, it's the oldest version of BVC.

### Features
- Checks for the `LICENSE` file existence to run.

# Quick Summary

| System | First version | Latest version | Features | Supported? |
| :---: | :---: | :---: | :---: | :--- |
| Upgraded Version Functions v1.5 | `v0.2.0a` | `v0.2.0a` | Key validation, version file presence check, version number check, LICENSE file presence check | ✅ Will be added on v0.2.0a |
| Upgraded Version Functions v1 | `v0.1.9-alpha` | `v0.1.9-alpha` | Version file presence check, version number check, LICENSE presence check | ⚠️ Will be replaced by v1.5 on v0.2.0a |
| Basic Version Checking v1.5 | `LBC_0.1.6-alpha` | `v0.1.8-alpha` | Version file presence check, LICENSE file presence check | ❌ Deprecated |
| Basic Version Checking v1 | `VSC_0.1.4-alpha` | `VSC_0.1.4-alpha` | Version file precense check, LICENSE file presence check | ❌ Deprecated |
| Basic Version Checking v0.5 | `development dev_0.1.1-alpha` | `BAT_0.1.3-alpha` | LICENSE file presence check | ❌ Deprecated |