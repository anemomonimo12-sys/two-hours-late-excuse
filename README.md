# Two Hours Late, One Perfect Excuse

A tiny program that writes one short text message — the excuse a worker
fires off to their boss after waking up two hours late — to
`/output/entry.txt`.

## Run

```sh
python3 main.py
```

That writes the entry text (24 words, well under the 180-character gate)
to `/output/entry.txt`. Set `OUTPUT_PATH` to write somewhere else, e.g.
for a local check:

```sh
OUTPUT_PATH=/tmp/entry.txt python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
