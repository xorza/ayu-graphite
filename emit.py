"""What every target builder does on the way out: name its file, spell a hex
value the way its format wants it, and write the result.

A builder still owns its own mapping and its own spelling — which role lands
on which key, and whether that key wants `rgb(R,G,B)` or `rrggbb`, is the whole
content of a target. What is shared here is the one hex parse under all of
those spellings, the formats more than one target writes, and the plumbing
around them, so every builder opens, writes and reports a file the same way."""
import json
import os


def beside(build_file: str, name: str) -> str:
    """`name` in the calling builder's own directory. Pass `__file__`."""
    return os.path.join(os.path.dirname(os.path.abspath(build_file)), name)


def write_bytes(path: str, data: bytes) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "wb") as f:
        f.write(data)
    print(f"wrote {path}")


def write_text(path: str, text: str) -> None:
    write_bytes(path, text.encode())


def write_json(path: str, value) -> None:
    write_text(path, json.dumps(value, indent=2))


def rgb_bytes(hex6: str) -> tuple[int, int, int]:
    """#rrggbb -> the three 0-255 channels."""
    h = hex6.lstrip("#")
    return int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)


def rgb_csv(hex6: str) -> str:
    """`R,G,B` — what both KDE INI formats store."""
    return "{},{},{}".format(*rgb_bytes(hex6))


def render_ini(sections: dict[str, dict[str, str]]) -> str:
    """The INI both KDE targets are written in."""
    out = []
    for section, kvs in sections.items():
        out.append(f"[{section}]")
        out += [f"{k}={v}" for k, v in kvs.items()]
        out.append("")
    return "\n".join(out)
