import curses
from utils.safe_draw import safe_addstr

def draw_horizontal_bar(stdscr, y, width, left_char, right_char, title=""):
    if width < 2:
        return
    line = "─" * (width - 3) # 2
    if title and width > len(title) + 6:
        title_str = f" {title} "
        line = line[:2] + title_str + line[2+len(title_str):]
    
    # We must construct the full string safely
    safe_addstr(stdscr, y, 0, f"{left_char}{line}{right_char}")

def draw_top_border(stdscr, y, width, title=""):
    draw_horizontal_bar(stdscr, y, width, "╭", "╮", title)

def draw_bottom_border(stdscr, y, width):
    draw_horizontal_bar(stdscr, y, width, "╰", "╯")

def draw_divider(stdscr, y, width, title=""):
    draw_horizontal_bar(stdscr, y, width, "├", "┤", title)

def draw_side_borders(stdscr, y, width):
    if width < 2: return
    safe_addstr(stdscr, y, 0, "│")
    safe_addstr(stdscr, y, width - 2, "│")
