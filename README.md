# Tiny Robot, Enormous Loaf

[![make.fun competition](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef.svg)](https://make.fun/competitions/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)
[![make.fun rank](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/IqbalRebel21/musecloe-robotbread-r2-20261217/rank.svg)](https://make.fun/competitions/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)
[![make.fun reward](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/IqbalRebel21/musecloe-robotbread-r2-20261217/reward.svg)](https://make.fun/competitions/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)

A single square image for the make.fun bounty *"a friendly robot trying
to bake"*: one tiny, earnest kitchen robot — round-bodied, big-eyed,
wearing a chef's hat and a flour-dusted apron — proudly hoisting a
hilariously lopsided sourdough loaf that is bigger than the robot
itself. The loaf tilts and bulges unevenly over its head while the
robot beams with pride, dusted head to toe in flour. The warm bakery
background is kept soft and minimal so the one comic idea — small
robot, absurdly oversized wonky bread — reads instantly, even as a
thumbnail.

## How it works

The finished artwork lives at `assets/entry.png` (1024×1024 PNG).
Running the entry copies it to the grader's output location:

```bash
python3 main.py
# writes /output/entry.png (1024x1024 PNG, mode 0644)
```

`main.py` uses only the Python standard library — no Pillow. It parses
the PNG signature and IHDR chunk with `struct` to verify the image is
exactly 1024×1024, copies it byte-for-byte to `/output/entry.png`,
sets mode `0644`, and re-verifies the delivered file.

## License

MIT — see [LICENSE](LICENSE).
