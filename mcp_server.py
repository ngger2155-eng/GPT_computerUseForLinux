"""stdio MCP server exposing limited local screen and mouse tools.

Run this server only on the machine whose desktop you intend to control.
"""
from __future__ import annotations

from io import BytesIO

import pyautogui
from mcp.server.fastmcp import FastMCP
from mcp.server.fastmcp.utilities.types import Image

from computer_use import check_coordinates, screen_info

mcp = FastMCP("Linux Computer Use")


@mcp.tool()
def get_screen_info() -> dict[str, int]:
    """Get the width and height of the active display in pixels."""
    return screen_info()


@mcp.tool()
def take_screenshot() -> Image:
    """Capture the current desktop and return it as an image for visual inspection."""
    image = pyautogui.screenshot()
    buffer = BytesIO()
    image.save(buffer, format="PNG")
    return Image(data=buffer.getvalue(), format="png")


@mcp.tool()
def move_mouse(x: int, y: int) -> dict[str, object]:
    """Move the pointer to pixel coordinates from the screen's top-left corner."""
    check_coordinates(x, y)
    pyautogui.moveTo(x, y)
    return {"moved_to": [x, y]}


@mcp.tool()
def click_mouse(
    x: int,
    y: int,
    button: str = "left",
    clicks: int = 1,
) -> dict[str, object]:
    """Click at pixel coordinates. Use left, right, or middle and one or two clicks."""
    if button not in {"left", "right", "middle"}:
        raise ValueError("button must be 'left', 'right', or 'middle'")
    if clicks not in {1, 2}:
        raise ValueError("clicks must be 1 or 2")
    check_coordinates(x, y)
    pyautogui.click(x=x, y=y, button=button, clicks=clicks, interval=0.12)
    return {"clicked_at": [x, y], "button": button, "clicks": clicks}


if __name__ == "__main__":
    # MCP stdio uses stdout for protocol messages; do not print there.
    mcp.run()
