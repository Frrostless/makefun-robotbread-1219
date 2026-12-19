"""He Carried It Himself, version 2: the handprint (champion).

Composition cluster: triumphant lift. A tiny flour-dusted kitchen
robot stands on tiptoe on a stool, holding a tray overhead with a
sourdough loaf far bigger than itself, bulging lopsidedly to one
side. A pale flour handprint is pressed into the crust, matching
the handprints on the robot's cheeks; its chef hat slides off, one
foot kicks up, and its huge eyes and open grin say it would carry
the loaf all day. The evidence of the struggle is the trophy.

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
