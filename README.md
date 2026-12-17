# safe-filename

Turn messy titles into safe, portable filenames.

## Features
- Transliterates accents to ASCII
- Collapses spaces/punctuation to a separator
- Caps length while preserving the extension
- No external dependencies (Python 3.9+ standard library only)

## Usage

```bash
python3 safe_filename.py 'My Video: Final (v2)!!.mp4'
python3 safe_filename.py --help
```

## Tests

```bash
python3 -m unittest test_safe_filename -v
```

## License

MIT
