@echo off
cd ..
cd ..

cls
echo ============================
echo TransportMan-CLI Build Script
echo ============================
echo.
echo Checking game version...
rem Executes "python main.py --version" and stores the output in a variable called "version".
for /f "delims=" %%i in ('python main.py --version') do set version=%%i
echo Game version: %version%
echo.
echo Checking if Python is installed...
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Python is not installed. Please install Python and try again.
    pause & exit /b 1
)
echo Creating virtual environment...
python -m venv venv
echo Virtual environment created successfully.
echo Initializing virtual environment...
call venv\Scripts\activate
echo Virtual environment activated.
echo Installing dependencies...
pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo Failed to install dependencies. Please check the requirements.txt file and try again.
    pause & exit /b 1
)
echo Dependencies installed successfully.
echo Building the game... This might take a while, please be patient.
pyinstaller --onefile main.py
if %errorlevel% neq 0 (
    echo Build failed. Please check the output for errors and try again.
    pause & exit /b 1
)

echo Optional Features:
rem Asks the user if wants to include the documentation in the build, copying the docs folder to the dist folder if yes.
set /p includeDocs=Do you want to include the documentation in the build? (y/n):
if /i "%includeDocs%"=="y" (
    echo Including documentation...
    xcopy /s /i docs dist\docs
    if %errorlevel% neq 0 (
        echo Failed to copy documentation. Please check the docs folder and try again.
        pause & exit /b 1
    )
    echo Documentation included successfully.
) else (
    echo Skipping documentation inclusion.
)
rem Asks the user if wants to keep the build/ folder, deleting it if no.
set /p keepBuild=Do you want to keep the build/ folder? Recommended to build the game faster in the future. (y/n):
if /i "%keepBuild%"=="n" (
    echo Deleting build/ folder...
    rd /s /q build
    if %errorlevel% neq 0 (
        echo Failed to delete build/ folder. Please check the folder and try again.
        pause & exit /b 1
    )
    echo build/ folder deleted successfully.
) else (
    echo Keeping build/ folder.
)
echo Finishing...
rem Copies version.txt, LICENSE, and README.md to the dist folder.
copy version.txt dist\version.txt
copy LICENSE dist\LICENSE
copy README.md dist\README.md
echo Cleaning up...
rd /s /q venv
echo Build completed successfully! The executable can be found in the 'dist' folder.
pause