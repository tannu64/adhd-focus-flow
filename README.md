# ADHD Focus Flow

A state-based productivity timer for people with ADHD. No fixed schedules - starts from current time and flows through phases with sound alerts and Windows notifications.

## Features

- **No fixed times** - reads system clock, flows forward from when you start
- **Sound notifications** - beeps to keep you on track without looking at screen
- **Windows toast notifications** - shows phase name in system notifications
- **Keyboard controls** - pause, skip, complete early, or quit anytime
- **Progress bar** - visual feedback on current phase

## Installation

```bash
pip install -r requirements.txt
```

## Usage

```bash
python focus_flow.py
```

## Controls

| Key | Action |
|-----|--------|
| `SPACE` | Complete phase early |
| `P` | Pause / Resume |
| `S` | Skip phase |
| `Q` | Quit |

## Default Phases

1. Setup + Green Tea (15 min)
2. Deep Work - Core Task (2 hrs)
3. Eat (20 min)
4. Deep Work - Continue (1 hr)
5. Prayer Break (40 min)
6. Deep Work - Finalize (1.5 hrs)
7. Walk in Park (30 min)
8. Low-energy Task (1 hr)
9. Review & Prep (1.5 hrs)

Edit `PHASES` list in `focus_flow.py` to customize.

## Files

- `focus_flow.py` - Main scheduler
- `sounds.py` - Windows system beep sounds

## License

MIT