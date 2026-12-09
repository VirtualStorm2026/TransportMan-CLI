#!/bin/bash
cd ..
cd ..
echo ============================
echo TransportMan-CLI Build Script
echo ============================
echo.
echo Checking game version...
# Executes "python main.py --version" and stores the output in a variable called "version".
version=$(python main.py --version)
echo Game version: $version
echo.
echo Checking if Python is installed...
# Executes "python --version" and stores the output in a variable called "python_version".
python_version=$(python --version)
if [ -z "$python_version" ]; then
    echo Python is not installed. Please install Python and try again.
    exit 1
fi
echo Creating virtual environment...
python -m venv venv
echo Activating virtual environment...
source venv/bin/activate
echo Virtual environment activated.
echo Installing dependencies...
pip install -r requirements.txt
echo Dependencies installed.
echo Building the game... This may take a while, please be patient.
# Executes "pyinstaller --onefile --noconsole main.py" and stores the output
pyinstaller --onefile main.py
echo Optional features:
# Asks the user if wants to include the documentation in the build, copying the docs folder to the dist folder.
read -p "Do you want to include the documentation in the build? (y/n) " include_docs
if [ "$include_docs" = "y" ]; then
    echo Including documentation...
    cp -r docs dist/docs
    echo Documentation copied.
else
    echo Documentation not included.
fi
# Asks the user if wants to keep the build/ folder, deleting it if no.
read -p "Do you want to keep the build/ folder? (y/n) " keep_build
if [ "$keep_build" = "y" ]; then
    echo Keeping build/ folder.
else
    echo Deleting build/ folder...
    rm -rf build
    echo build/ folder deleted.
fi
echo Finishing...
# Copies version.txt, LICENSE, and README.md to the dist folder.
cp version.txt dist/version.txt
cp LICENSE dist/LICENSE
cp README.md dist/README.md
echo Build completed successfully! The executable can be found in the dist/ folder.
# Wait for user input to end the script.
read -p "Press Enter to exit..." dummy