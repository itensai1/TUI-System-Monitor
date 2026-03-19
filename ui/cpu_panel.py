from utils.safe_draw import safe_addstr

def draw_cpu(stdscr, y, x, w, cpu, cores):
    bar_width = 30
    filled = int((cpu / 100.0) * bar_width)
    bar = "█" * filled + "░" * (bar_width - filled)
    safe_addstr(stdscr, y+1, x, f"CPU Total: [{bar}] {cpu:5.1f}%")
    
    col_width = 35
    y_offset = 3
    x_offset = 0
    
    for i, c in enumerate(cores):
        core_bar_width = 10
        core_filled = int((c / 100.0) * core_bar_width)
        core_bar = "█" * core_filled + "░" * (core_bar_width - core_filled)
        
        safe_addstr(stdscr, y + y_offset, x + x_offset, f"Core {i:2d}: [{core_bar}] {c:5.1f}%", c)
        
        x_offset += col_width
        if x + x_offset + col_width > w:
            x_offset = 0
            y_offset += 1
            
    return y_offset + (1 if x_offset != 0 else 0)