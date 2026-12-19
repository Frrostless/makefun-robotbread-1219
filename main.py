"""He Carried It Himself, version 1: the waiter pose.

Composition cluster: proud presentation. A tiny flour-dusted kitchen
robot in a crooked chef hat and one oversized oven mitt presents a
hilariously lopsided sourdough loaf on a tray like a fancy waiter,
eyes closed in a blissful grin, one foot kicked up for balance. The
loaf swells on one side and trails off flat on the other, and a puff
of flour bursts beneath it: the triumph is clearly bigger than the
baker.

The picture ships in this repository as entry.png (1024x1024, under
1 MiB); this program writes it to the output directory unchanged, so
the judged pixels are exactly the composed ones and every run is
deterministic. Two composed versions are committed as successive
revisions, the stronger one last.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.png")
    shutil.copyfile(os.path.join(HERE, "entry.png"), path)
    os.chmod(path, 0o644)
    print(path)


if __name__ == "__main__":
    main()
