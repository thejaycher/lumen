# Lumen

A minimalist real-time strategy game of orbiting light. Take stars, choose a doctrine,
and annihilate rival streams mid-flight. Ten missions, then free play.

**▶ [Play it](https://thejaycher.github.io/lumen/)** — works on desktop and touch.

No build step, no dependencies, no network calls. The whole game is one ~50 KB HTML
file: WebGL for the dots, Canvas 2D for the interface, and a simulation that runs in
about 1 ms a frame.

## How it plays

A star holds a **garrison** — a number, not a cloud — and produces more over time.
Dots exist only while travelling, so an attacker simply has to reach a star. Out in
open space every dot trades one for one, whichever shape it is.

Each star is tooled for one of three doctrines, and produces dots of that kind:

| | Attack | Defend |
|---|---|---|
| ● Circle | 2 | 2 |
| ▲ Triangle | **3** | 1 |
| ■ Square | 1 | **3** |

*Attack* is damage dealt on reaching a hostile star; *defend* is what a dot is worth
standing as garrison. So cracking ten circles takes eleven circles, seven triangles,
or twenty-one squares.

Upgrading is a grid — level on one axis, doctrine on the other. Climbing a level costs
the same whatever you are tooled for; retooling sideways is cheap; doing both at once
carries a premium. Every job devours the garrison while it runs, which leaves the star
bare — that exposure is the whole gamble.

## Controls

**Mouse** — left-click your stars to pick them (picks stack), right-click a target to
send. Double-click for upgrade paths; hold <kbd>shift</kbd> to climb while retooling.
Right-click a working star with nothing picked to abandon the job and take 80% back.

**Touch** — tap your stars to pick, tap a target to send, or drag from a star straight
onto its target. Press and hold for upgrade paths.

<kbd>A</kbd> all yours · <kbd>S</kbd> speed · <kbd>H</kbd> notes · <kbd>space</kbd>
pause · <kbd>R</kbd> restart · <kbd>M</kbd> campaign · <kbd>D</kbd> opponent skill
(skirmish only)

## Working on it

`index.html` is the whole game and opens directly in a browser — no server needed.
`build.py` derives `artifact.html`, a fragment used for hosting elsewhere.

## Credit

Built with [Claude Code](https://claude.com/claude-code). Inspired by Auralux.
