# Project README template

Copy this into `projects/<project-name>/README.md` for every new project, then delete the guidance in brackets.

````markdown
# Project name

[One or two sentences: what it does and who it is for.]

## Idea

[The problem, and the approach in 3 to 5 steps. Say what is interesting or new compared with earlier projects.]

## Files

| File | Role |
|---|---|
| [app.py](app.py) | [Entry point: this is the file you run] |

## Libraries used and why

| Library | Why |
|---|---|
| `library` | [One line on why it was chosen] |

## Setup

[Keys needed (names only, never values), and the pip install line.]

## How to run

[Exact commands, including which folder to run them from.]

## Output

![Describe the screenshot](assets/name.png)

[One or two lines on what the screenshot shows.]

## Known limits / next steps

- [Honest list of what is missing or fragile.]

[← Back to main README](../../README.md)
````

## Checklist before committing

- Screenshots are in the project's `assets/` folder and named `<what>.png` (add `_cmd` for terminal shots).
- No keys in code or screenshots; `.env` stays untracked.
- No scratch or test files left in the folder.
- A row added to the featured table in the root [README.md](../README.md) and an entry in [notes/day-log.md](../notes/day-log.md).
- Shared helper code goes in [common/](../common/web_scraper.py), not copied between projects.
