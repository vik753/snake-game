# AGENTS.md

## Project snapshot
- This repo is a single-file Python Turtle prototype; all gameplay, rendering, and input live in `main.py`.
- There are no discovered prior AI instruction files or `README.md`; this document is the primary agent guide.
- Runtime dependencies are Python standard library only: `time` and `turtle`.

## Architecture and control flow
- `screen = Screen()` is created at module import time, then configured with a fixed 600x600 window, `slategrey` background, and title `Snake Game`.
- `Snake` owns the game state through `self.segments`, a list of `turtle.Turtle` squares created from `starting_position = ((0, 0), (-20, 0), (-40, 0))`.
- Movement is frame-driven, not event-driven: the top-level `while game_is_on` loop calls `screen.update()`, sleeps `0.1`, then calls `snake.move()`.
- `Snake.move()` propagates segment positions back-to-front, then advances the head by 20 pixels. Preserve this spacing if you add food, collision, or growth logic.
- `Snake.left()` currently rotates each follower to its predecessor's heading, then turns the head left by 90 degrees.

## Important codebase-specific caveats
- Input binding currently happens after the infinite loop:
  - `screen.onkey(snake.left, "Left")`
  - `screen.listen()`
- Because of that placement, the left-arrow control is not active during gameplay. If you work on controls, register listeners before entering the loop.
- There is no `if __name__ == "__main__":` guard, so importing `main.py` will start the window and loop immediately.

## Editing guidance
- Keep examples and fixes centered in `main.py` unless you are intentionally refactoring out classes/modules.
- Preserve the existing Turtle pattern: `penup()`, `goto(...)`, `shape("square")`, `color("yellow")` for body segments.
- Reuse the 20-pixel grid already implied by coordinates and `forward(20)`; mixing grid sizes will break segment alignment.
- Top-level names are simple and tutorial-style (`snake`, `game_is_on`, `starting_position`); match that style unless doing a deliberate cleanup.

## Developer workflows
- Syntax check from project root:
  ```bash
  python3 -m py_compile main.py
  ```
- Run the game locally with a GUI-capable Python environment:
  ```bash
  python3 main.py
  ```
- This project uses the macOS/desktop Turtle window; headless CI or terminal-only environments will not exercise gameplay.

## Useful reference points
- `main.py:4-7` — screen setup and window identity.
- `main.py:9-20` — snake construction and initial body layout.
- `main.py:22-33` — movement and turning behavior.
- `main.py:36-48` — game loop, input registration, and shutdown behavior.

