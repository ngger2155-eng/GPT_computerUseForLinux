#!/usr/bin/env python3
"""Small local Linux screen and mouse control prototype.

Requires a graphical X11 session. Wayland compositors generally restrict
synthetic input and screen capture; see README.md.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

try:
    import pyautogui
except Exception as exc:  # Include display/session initialization failures.
    pyautogui = None
    _IMPORT_ERROR = exc
else:
    _IMPORT_ERROR = None


def require_desktop() -> None:
    if pyautogui is None:
        print(
            "Could not initialize desktop control. Ensure you are in a graphical "
            "X11 session and install the requirements. "
            f"Details: {_IMPORT_ERROR}",
            file=sys.stderr,
        )
        raise SystemExit(2)


def screen_info() -> dict[str, int]:
    require_desktop()
    size = pyautogui.size()
    return {"width": int(size.width), "height": int(size.height)}


def check_coordinates(x: int, y: int) -> None:
    size = screen_info()
    if not (0 <= x < size["width"] and 0 <= y < size["height"]):
        raise ValueError(
            f"Coordinates ({x}, {y}) are outside the screen "
            f"(0..{size['width'] - 1}, 0..{size['height'] - 1})."
        )


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Local Linux screen inspection and mouse control."
    )
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("screen-info", help="Print screen dimensions as JSON.")

    shot = sub.add_parser("screenshot", help="Capture the screen to a PNG file.")
    shot.add_argument("path", type=Path, help="Output PNG path.")

    move = sub.add_parser("move", help="Move the pointer to screen coordinates.")
    move.add_argument("x", type=int)
    move.add_argument("y", type=int)

    click = sub.add_parser("click", help="Move to coordinates and click.")
    click.add_argument("x", type=int)
    click.add_argument("y", type=int)
    click.add_argument("--button", choices=("left", "right", "middle"), default="left")
    click.add_argument("--clicks", type=int, choices=(1, 2), default=1)

    args = parser.parse_args()
    require_desktop()

    try:
        if args.command == "screen-info":
            print(json.dumps(screen_info()))
        elif args.command == "screenshot":
            args.path.parent.mkdir(parents=True, exist_ok=True)
            pyautogui.screenshot().save(args.path)
            print(json.dumps({"saved": str(args.path.resolve())}))
        elif args.command == "move":
            check_coordinates(args.x, args.y)
            pyautogui.moveTo(args.x, args.y)
            print(json.dumps({"moved_to": [args.x, args.y]}))
        elif args.command == "click":
            if args.clicks < 1:
                raise ValueError("--clicks must be positive.")
            check_coordinates(args.x, args.y)
            pyautogui.click(
                x=args.x,
                y=args.y,
                button=args.button,
                clicks=args.clicks,
                interval=0.12,
            )
            print(
                json.dumps(
                    {
                        "clicked_at": [args.x, args.y],
                        "button": args.button,
                        "clicks": args.clicks,
                    }
                )
            )
    except Exception as exc:
        print(f"Error: {exc}", file=sys.stderr)
        raise SystemExit(1) from exc


if __name__ == "__main__":
    main()
