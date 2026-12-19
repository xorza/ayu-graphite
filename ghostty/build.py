#!/usr/bin/env python3
"""Read ../ayu-graphite.toml and emit ./ayu-graphite.ghostty (Ghostty theme).

A Ghostty theme is a Ghostty config file: `key = value` lines, with one
`palette = N=#rrggbb` line per ANSI slot. Each key takes the role zed/build.py
gives the same part of Zed's terminal."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import emit
from palette import Palette, Scheme, load_palette

# Zed draws SGR 2 text at this alpha, set in its terminal_element.rs and out
# of a theme's reach. Ghostty fades faint text the same way and has no slots
# for the palette's dim row.
FAINT_OPACITY = 0.7


def build_ghostty(p: Palette) -> list[tuple[str, str]]:
    ansi = [
        p.ansi_black, p.ansi_red, p.ansi_green, p.ansi_yellow,
        p.ansi_blue, p.ansi_magenta, p.ansi_cyan, p.ansi_white,
        p.ansi_bright_black, p.ansi_bright_red, p.ansi_bright_green,
        p.ansi_bright_yellow, p.ansi_bright_blue, p.ansi_bright_magenta,
        p.ansi_bright_cyan, p.ansi_bright_white,
    ]
    return [
        ("background", p.bg),
        ("foreground", p.text),
        *(("palette", f"{slot}={color}") for slot, color in enumerate(ansi)),
        ("faint-opacity", str(FAINT_OPACITY)),
        # Zed's terminal cursor is its first player's.
        ("cursor-color", p.ansi_blue),
        ("cursor-text", p.bg),
        ("selection-background", p.selection_bg),
        # Unset, Ghostty inverts selected text to the window background.
        ("selection-foreground", "cell-foreground"),
        # Zed lays its match colors over the text at 40 %. Ghostty has no alpha
        # here, so the fills are solid and carry the ink made for bright fills.
        ("search-background", p.search_highlight),
        ("search-foreground", p.on_accent),
        ("search-selected-background", p.search_match_active),
        ("search-selected-foreground", p.on_accent),
        ("split-divider-color", p.border),
    ]


def main() -> None:
    entries = build_ghostty(load_palette(Scheme.DARK))
    emit.write_text(emit.beside(__file__, "ayu-graphite.ghostty"),
                    "".join(f"{key} = {value}\n" for key, value in entries))


if __name__ == "__main__":
    main()
