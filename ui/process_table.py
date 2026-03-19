import curses
from utils.safe_draw import safe_addstr

def draw_process_table(stdscr, processes, y, x, w, h, selected, offset):
    header = "PID     CPU%    MEM%    NAME"
    safe_addstr(stdscr, y, x, header)
    
    visible_rows = h - y - 2
    if visible_rows <= 0: return
    
    visible = processes[offset : offset + visible_rows]
    
    for i, p in enumerate(visible):
        row_index = offset + i
        cpu = p.get('cpu_percent') or 0.0
        mem = p.get('memory_percent') or 0.0
        
        row = f"{p['pid']:<8}{cpu:<8.1f}{mem:<8.2f}{p['name']}"
        
        try:
            if row_index == selected:
                stdscr.addstr(y + 1 + i, x, row[:w-x-2].ljust(w-x-2), curses.color_pair(3) | curses.A_BOLD)
            else:
                safe_addstr(stdscr, y + 1 + i, x, row)
        except curses.error:
            pass