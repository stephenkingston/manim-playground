# Manim Scratchpad

```
uv sync
```

# Run manimgl interactive mode

```
./.venv/bin/manimgl ./main.py HelloWorld -se 6
```

- 6 is the line number with a section comment like this:

```
# Create line
```

This will stop the rendering at that comment. To render
subsequent lines, write some code, copy it and run

```
checkpoint_paste()
```

in the terminal. This will render the scene from that point on.
