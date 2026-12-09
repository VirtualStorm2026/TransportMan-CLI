READ THIS BEFORE USING THE SCRIPT! IT COULD HAVE RELEVANT INFORMATION!

Quick summary:
The build script will help you build quickly the game, no commands, no manual intervention, just an automatized process.

How it works:
1. Informs you the version you are working with.
2. Checks if Python is installed.
3. Creates and initializes a virtual environment (to prevent unnecessary packages to be included with the build and not break your Python installation)
4. Installs and runs Pyinstaller to compile the game
5. When it's done, results go to the dist folder
6. Asks the user to include basic documentation (the markdown files)

If anything goes wrong using the script, we recommend instead doing the manual building, detailed in the building guide in the project wiki.

When to use manual building:
- Custom building flags
- Include specific files
- Any error happens using the script