# GPT Computer Use for Linux

A small local prototype for inspecting the screen and controlling the mouse from a console. The planned next step is to expose these operations as tools through an MCP server so a GPT can inspect screenshots, choose approximate coordinates, and act on the desktop.

## Current prototype

- Print the display width and height.
- Capture a screenshot to a PNG.
- Move the pointer to a screen coordinate.
- Click at a coordinate with left, right, or middle button (single or double click).

This prototype only runs commands you explicitly enter. It does not accept arbitrary shell commands, run in the background, or connect to a remote service.

## Requirements and setup

Use a graphical **X11** session. Standard Wayland sessions restrict applications from capturing the whole desktop and generating global mouse input; support needs a compositor-specific portal or remote-desktop integration and is not included yet.

On Debian/Ubuntu-based systems:

```bash
sudo apt update
sudo apt install python3-venv python3-tk python3-dev scrot
git clone https://github.com/ngger2155-eng/GPT_computerUseForLinux.git
cd GPT_computerUseForLinux
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
```

Check the session type with:

```bash
echo "$XDG_SESSION_TYPE"
```

It should report `x11`. Log out and select an Xorg/X11 session at the login screen if your desktop is using Wayland.

## Commands

```bash
python computer_use.py screen-info
python computer_use.py screenshot screenshots/desktop.png
python computer_use.py move 500 300
python computer_use.py click 500 300
python computer_use.py click 500 300 --button right
python computer_use.py click 500 300 --clicks 2
```

Coordinates start at the top-left corner: `(0, 0)`. The program checks that movement and click coordinates fall within the display.

## Planned direction

1. Add an MCP server exposing screen information, screenshot capture, pointer movement, and clicks.
2. Return screenshots in a form the connected model can inspect.
3. Add safer interaction controls and desktop/session compatibility options.

The MCP server should be launched locally by the user and should expose only the specific computer-use tools, not a general-purpose shell.
