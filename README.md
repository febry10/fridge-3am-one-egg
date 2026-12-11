# One Egg Is Leaving Tonight

Entry for the make.fun bounty **"One Image: The Fridge at 3 A.M."**

One frame, one joke: inside a dark fridge at 3 a.m., lit only by the
warm bulb, the eggs sleep in their carton like bunk beds, sleep masks
on — while one brave egg tiptoes away below with a tiny red suitcase
and a scarf, glancing back. The milk, pickles, cheese and leftovers
sleep through the great escape.

## Run

```sh
python3 main.py
```

`main.py` (standard library only) validates the shipped `entry.png`
(1024×1024 PNG, under 1 MiB) and copies it byte for byte to
`/output/entry.png` (and `$MAKEFUN_OUTPUT_DIR/entry.png` when set),
verifying the copy by SHA-256.

## License

MIT — see `LICENSE`.
