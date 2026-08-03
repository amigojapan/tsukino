## Tsukino editor -- Next generation TUI editor for python and text files!

![License](https://img.shields.io/badge/license-GPLv3-blue.svg)
![Platform](https://img.shields.io/badge/platform-Linux-green.svg)
![Language](https://img.shields.io/badge/language-Python%20%7C%20FreeBASIC-orange.svg)

<a href="https://youtu.be/j68r5kpmhTY?si=xlR0GXXwGJfTu3AM"><img src="https://upload.wikimedia.org/wikipedia/commons/b/b8/YouTube_play_button_icon_%282013%E2%80%932017%29.svg" alt="Watch the video" width="100"></a>

![screenshot](https://raw.githubusercontent.com/amigojapan/rad-tui-IDE/refs/heads/main/tsukinoeditor.png)


## Installation & Usage Guide

### Linux (Debian / Ubuntu / Linux Mint)

**1. Install Python and venv**
Ensure your system repositories are up to date and install Python 3 along with the `venv` module:
```bash
sudo apt update
sudo apt install python3 python3-venv python3-pip
```

**2. Setup**
Create a virtual environment in your home directory, activate it, and launch the application:
```bash
cd ~
python3 -m venv rad-tui-ide
source rad-tui-ide/bin/activate
pip install tsukino
```
*(Note: For Arch, Fedora, or other distributions, use your respective package manager like `pacman` or `dnf` to install Python 3.)*


### macOS

**1. Install Homebrew**
Run the following command in your terminal to install Homebrew (if you haven't already):
```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```

**2. Install Python**
Update Homebrew and install Python 3:
```bash
brew update
brew install python3
```

**3. Setup**
Create a virtual environment, install the package, and run the IDE:
```bash
cd ~
python3 -m venv rad-tui-ide
source rad-tui-ide/bin/activate
pip install tsukino
```


### Windows

**1. Install Python**
Download and install Python 3 from the [official Python website](https://www.python.org/downloads/) or via the Microsoft Store. **Make sure to check the box that says "Add Python to PATH"** during installation.

**2. Setup **
Open PowerShell or Command Prompt and run the following commands:
```powershell
cd $env:USERPROFILE
python -m venv rad-tui-ide

# Activate the virtual environment
# On PowerShell:
Set-ExecutionPolicy RemoteSigned -Scope CurrentUser
.\rad-tui-ide\Scripts\Activate.ps1
# Or on Command Prompt:
# .\rad-tui-ide\Scripts\activate.bat

# Install and run
pip install tsukino
pip install windows-curses
```


## run

first:
macos and linux:
```bash
source rad-tui-ide/bin/activate
```

windows:
```powershell
Set-ExecutionPolicy RemoteSigned -Scope CurrentUser
.\rad-tui-ide\Scripts\Activate.ps1
```

```bash
tsukino filename.py
```

or
```bash
tsukino filename.txt
```
