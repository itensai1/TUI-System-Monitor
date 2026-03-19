from utils.safe_draw import safe_addstr

def draw_memory(stdscr, y, x, w, mem):
    bar_width = 30
    filled = int((mem["percent"] / 100.0) * bar_width)
    bar = "█" * filled + "░" * (bar_width - filled)
    
    gb_used = mem['used'] / (1024**3)
    gb_total = mem['total'] / (1024**3)
    
    text = f"Memory:    [{bar}] {gb_used:5.2f}/{gb_total:5.2f} GB ({mem['percent']:5.1f}%)"
    safe_addstr(stdscr, y, x, text)
    return 1