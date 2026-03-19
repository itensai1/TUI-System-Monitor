import curses

def color_code(level):

    if level < 0:
        color = 0
    elif level < 40:
        color = 1
    elif level < 70:
        color = 4
    else:
        color = 2

    return color

    
def safe_addstr(stdscr, y, x, text, level = -1):

    h, w = stdscr.getmaxyx()

    if y >= h:
        return

    text = text[:w-x-1]

    try:
        stdscr.addstr(y, x, text,curses.color_pair(color_code(level)))
    except:
        pass