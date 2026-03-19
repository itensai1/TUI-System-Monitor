from collections import deque
from utils.safe_draw import safe_addstr

max_history = 120
history = deque(maxlen=max_history)

levels = " ▂▃▄▅▆▇█"

def update_graph(value, max_w):
    global history
    if len(history) >= max_w:
        history.popleft()
    history.append(value)

def draw_graph(stdscr, y, x, w):
    amount = max(1, w - x - 2)
    start_idx = max(0, len(history) - amount)
    data = list(history)[start_idx:]
    
    for i, v in enumerate(data):
        level = int((v / 100.0) * 7)
        level = max(0, min(7, level))
        char = levels[level]
        safe_addstr(stdscr, y, x + i, char, v)
        
    return 1