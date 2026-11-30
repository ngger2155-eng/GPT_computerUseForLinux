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

## Connect an MCP host

Configure your MCP client to launch the server as a local stdio process. Example configuration (replace the paths if your clone is elsewhere):

```json
{
  "mcpServers": {
    "linux-computer-use": {
      "command": "/home/george/GPT_computerUseForLinux/.venv/bin/python",
      "args": [
        "/home/george/GPT_computerUseForLinux/mcp_server.py"
      ]
    }
  }
}
```

Restart or refresh the MCP host after saving its configuration. The host must support local stdio MCP servers. Its process must inherit access to your graphical session's display (including `DISPLAY` and, if needed, `XAUTHORITY`).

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
