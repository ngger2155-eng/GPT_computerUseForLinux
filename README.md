# GPT Computer Use for Linux

A local Linux program for inspecting the screen and controlling the mouse. The console prototype works, and this repo now includes an MCP server that exposes the same limited actions to a compatible MCP host. A model can request a screenshot, inspect the returned image, and use coordinates for pointer movement or clicks.

## Current tools

- `get_screen_info`: display width and height.
- `take_screenshot`: captures the desktop and returns a PNG image to the MCP client.
- `move_mouse`: moves the pointer to a pixel coordinate.
- `click_mouse`: left, right, or middle click; one or two clicks.

The server does not expose arbitrary shell commands or keyboard input. Mouse clicks can activate controls in the logged-in desktop, so connect it only to a trusted local MCP host.

## Requirements

Use a graphical **X11** session. Standard Wayland sessions restrict global screen capture and synthetic input; compositor-specific portal support is not implemented yet.

On Debian/Ubuntu-based systems:

```bash
sudo apt update
sudo apt install python3-venv python3-tk python3-dev scrot
git clone https://github.com/ngger2155-eng/GPT_computerUseForLinux.git
cd GPT_computerUseForLinux
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Check the session type:

```bash
echo "$XDG_SESSION_TYPE"
```

It should report `x11`. Screen capture also requires Pillow and PyScreeze; these are listed explicitly in `requirements.txt`.

## Run the MCP server manually

With the virtual environment active:

```bash
python mcp_server.py
```

The process waits silently for an MCP client over standard input/output. That is expected. Press `Ctrl+C` to stop it when running manually.

## Use it from ChatGPT Desktop

This repository includes a local plugin and repo marketplace for ChatGPT Desktop:

- `plugins/linux-computer-use/plugin.json` identifies the plugin.
- `plugins/linux-computer-use/mcp.json` tells the desktop host to launch the local Python server over stdio.
- `.agents/plugins/marketplace.json` makes the plugin discoverable from this repository.

The MCP command is configured for this clone path:

```text
/home/george/GPT_computerUseForLinux/.venv/bin/python
/home/george/GPT_computerUseForLinux/mcp_server.py
```

After pulling the repo changes, open this repository in ChatGPT Desktop and restart the app. Open the Plugins Directory, select the local/repo marketplace, and install **Linux Computer Use**. Then start a new desktop chat, select or mention the plugin, and ask it to call `get_screen_info` or `take_screenshot`.

If you cloned the project somewhere else, edit `plugins/linux-computer-use/mcp.json` and replace the paths to Python, `mcp_server.py`, and the working directory with your clone path. The app must run in your logged-in graphical X11 session so it can access the display.

## Configure another MCP host

For an MCP host that accepts local stdio servers directly, use the Python and script paths above as its command and argument. Restart or refresh that host after saving the configuration.

## Existing console commands

The standalone console remains available:

```bash
python computer_use.py screen-info
python computer_use.py screenshot screenshots/desktop.png
python computer_use.py move 500 300
python computer_use.py click 500 300
python computer_use.py click 500 300 --button right
python computer_use.py click 500 300 --clicks 2
```

Coordinates start at the top-left corner: `(0, 0)`; movement and clicks are checked against the display bounds.

## Next

Add keyboard input and improve desktop/session support, then test the MCP server against the specific host you plan to use.
