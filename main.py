"""The Dust Bunny Rolled Between Them.

A wordless standoff told entirely in posture and light. On the left of a
sun-warmed carpet, a round white robot vacuum has frozen mid-patrol: its
bristle brush is lifted like a raised eyebrow and its small lamp-eyes have
narrowed to suspicious slits. On the right, in the foreground, a single
orange-striped sock stands impossibly upright, toe pointed forward, heel
planted, refusing to be the next thing swallowed. Neither opponent moves.
Between them, exactly on the invisible line neither dares to cross first, a
small grey dust bunny has rolled into frame and stopped -- the accidental
referee, the tumbleweed of the living room, the only witness.

The comedy needs no caption because the western grammar is already there:
long window-light shadows raking across the carpet like a dusty main street
at high noon, a blurred sofa looming behind them like distant mesas, and
two rivals sizing each other up over the smallest possible stakes. The
vacuum has the machinery, the sensors, the whole floor mapped; the sock has
nothing but nerve and a stripe pattern. That imbalance is the joke, and the
dust bunny rolling between them is the beat where the audience realizes
both of them are waiting for the other to blink.

This entry ships the finished illustration as entry.png beside this file.
The script below simply reads those bytes from its own directory, located
through __file__ so it works from any working directory, and writes them
unchanged into the output directory named by the MAKEFUN_OUTPUT_DIR
environment variable, which the grader provides. No image is embedded in
the source, no network is touched, and only the standard library is used.
"""

import os


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    with open(source, "rb") as handle:
        payload = handle.read()
    if not payload.startswith(b"\x89PNG\r\n\x1a\n"):
        raise ValueError("entry.png beside main.py is not a PNG file")
    destination = os.path.join(os.environ["MAKEFUN_OUTPUT_DIR"], "entry.png")
    with open(destination, "wb") as handle:
        handle.write(payload)


if __name__ == "__main__":
    main()
