import curses

def handle_key(key):

    if key == ord("q"):
        return "quit"

    if key == curses.KEY_DOWN:
        return "down"

    if key == curses.KEY_UP:
        return "up"

    if key == ord("k"):
        return "kill"

    if key == ord("c"):
        return "sort_cpu"

    if key == ord("m"):
        return "sort_mem"

    if key == ord("p"):
        return "sort_pid"