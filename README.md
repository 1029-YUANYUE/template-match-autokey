# Template Match AutoKey

**Real-time screen recognition and automatic triggering** powered by OpenCV template matching.

A lightweight Python tool that watches a region of the screen, recognizes known UI templates with multi-template matching, and issues keyboard actions when a template is matched.

> Replace this placeholder with a ~5 second demo GIF: show the recognition boxes locking onto the target while the key is triggered.
>
> `![demo](docs/demo.gif)`

## How it works

1. **Grab screen** — `mss` captures the detection region in milliseconds.
2. **Downscale** — the frame is scaled (e.g. 0.5x) to balance speed and accuracy.
3. **Match** — every template in `templates/` is matched in a single pass with multi-template OpenCV matching.
4. **Decide** — matches above each template's confidence threshold (`thresh`) trigger the configured action; optional counters add limited-time sequences.
5. **Execute** — `pyautogui` dispatches a single key, a key sequence, or a held key with the configured `press_time` and `click_interval`.

## Performance notes

Ordered by real-world impact:

1. **Downscale factor** — lowering `SCALE_FACTOR` (0.5 → 0.3) gives the largest speedup; raise it back to 0.75–1.0 when recognition accuracy matters more.
2. **Narrow the detection area** — shrinking `DETECT_AREA` cuts the pixels processed every frame.
3. **Template count** — keep only the templates you actually need; matching cost scales partly with the number of templates.
4. **Threshold tuning** — a well-chosen `thresh` avoids wasted work on weak candidates.

Screenshot capture uses `mss`, roughly 5–10x faster than the `pyautogui` screenshot API on typical Windows setups.

## Limitations

- **Scale sensitivity** — template matching degrades quickly when the on-screen target is resized; re-capture templates if display resolution or UI scale changes.
- **Rotation sensitivity** — matching is translation-only (no rotation invariance); a rotated target will not match.
- **Visual changes break templates** — theme changes, skins, or updated icons require new templates.
- **Background/similarity ambiguity** — visually similar regions can produce false positives; raise `thresh` or narrow the detection area.
- **Single-screen assumption** — the detection region must cover where the target appears (multi-monitor setups may need coordinate adjustment).

## Usage boundaries

Use the tool only where automatic key input is permitted. In games or other applications, follow the relevant terms of service. You are responsible for how you use it.

## Quick start

### Requirements

- Python 3.7+
- Windows / macOS / Linux

### Windows

Double-click `启动.bat` — it checks the environment and launches the tool.

### macOS / Linux

```bash
chmod +x 启动.sh
./启动.sh
```

### Manual

```bash
pip install -r requirements.txt
python main.py
```

Put template images into `templates/`, then run `python main.py`.

## Configuration

All configuration lives at the top of `main.py`:

```python
DETECT_AREA = (0, 0, 1000, 700)      # (left, top, right, bottom)
SCALE_FACTOR = 0.5                   # downscale ratio; 0.5 is a good default
DETECT_INTERVAL = 0.001              # main-loop interval in seconds
I_PRESS_THRESHOLD = 3                # long-press count before extra action
TARGET34_ESC_THRESHOLD = 10          # counter before F5 is pressed
```

### Template entries

```python
{
    "template_path": "target7.png",  # file name in templates/
    "key": "shiftleft",              # a key or a list of keys
    "press_time": 2.75,              # hold duration in seconds
    "thresh": 0.7,                   # match confidence (0..1)
    "click_times": 5,                # number of presses
    "click_interval": 0.05           # delay between presses
}
```

### Key modes

- **Single key:** `{"key": "y", "press_time": 0.1, ...}`
- **Key sequence:** `{"key": ["k", "f", "l"], ...}`
- **Long press:** `press_time > 0.1` triggers a held key, e.g. `{"key": "shiftleft", "press_time": 2.75, ...}`

## Counters

- **`i` long-press counter** — after `I_PRESS_THRESHOLD` consecutive long presses of `i`, `y` is pressed automatically.
- **`target34` counter** — after `TARGET34_ESC_THRESHOLD` triggers of `esc` on `target34.png`, `F5` is pressed.

## FAQ

- **No reaction on start** — check that every template referenced in `main.py` exists in `templates/` with an exact file-name match.
- **Too many false triggers** — raise `thresh` (e.g. 0.7 → 0.85), raise `SCALE_FACTOR`, and re-check templates against the current screen.
- **Too slow** — lower `SCALE_FACTOR`, shrink `DETECT_AREA`, and remove unused templates.
- **Stop the program** — press `Ctrl + C` in the terminal.

## Notes

1. Template file names must match the `template_path` values exactly.
2. Every template must be placed under `templates/`.
3. `DETECT_AREA` must cover where the target appears.
4. Respect the terms of service of any application you use this with.

## License

MIT — see [LICENSE](LICENSE).
