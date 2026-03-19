# TUI System Monitor

A simple, terminal-based system monitor written in Python.

![TUI System Monitor Screenshot](screenshot.png)

## Features
- Real-time CPU usage monitoring (Total & Per-Core).
- Scrolling ASCII history graph for CPU.
- Memory usage statistics.
- Process manager: view processes, sort by CPU (`c`), Memory (`m`), or PID (`p`), and kill (`k`) processes.

## Setup

```bash
pip install -r requirements.txt
```

## Usage

```bash
python main.py
```

### Controls

| Key | Action |
| :--- | :--- |
| **Up / Down Arrow** | Navigate process list |
| **c** | Sort processes by CPU usage |
| **m** | Sort processes by Memory usage |
| **p** | Sort processes by PID |
| **k** | Kill the currently selected process |
| **q** | Quit the application |
