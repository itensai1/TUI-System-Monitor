import curses
import time

from system.cpu import cpu_total, cpu_per_core
from system.memory import memory_info
from system.processes import get_processes, sort_processes, kill_process

from ui.colors import init_colors
from ui.cpu_panel import draw_cpu
from ui.memory_panel import draw_memory
from ui.process_table import draw_process_table
from ui.graph import update_graph, draw_graph
from ui.box_draw import draw_top_border, draw_bottom_border, draw_divider, draw_side_borders

from controls.keyboard import handle_key

def app(stdscr):
    curses.curs_set(0)
    stdscr.nodelay(True)
    init_colors()

    selected = 0
    offset = 0
    sort_mode = "cpu"

    while True:
        h, w = stdscr.getmaxyx()
        if h < 10 or w < 40:
            stdscr.clear()
            stdscr.addstr(0,0, "Terminal too small.")
            stdscr.refresh()
            time.sleep(0.5)
            continue
            
        stdscr.clear()

        cpu = cpu_total()
        cores = cpu_per_core()
        mem = memory_info()
        
        update_graph(cpu, w - 4)
        processes = sort_processes(get_processes(), sort_mode)

        draw_top_border(stdscr, 0, w, "System Monitor (Q: Quit)")
        
        y = 1
        y += draw_cpu(stdscr, y, 2, w, cpu, cores)
        
        draw_divider(stdscr, y, w, "CPU History")
        y += 1
        y += draw_graph(stdscr, y, 2, w)
        
        draw_divider(stdscr, y, w, "Memory")
        y += 1
        y += draw_memory(stdscr, y, 2, w, mem)
        
        draw_divider(stdscr, y, w, "Processes")
        y += 1
        
        draw_process_table(stdscr, processes, y, 2, w, h, selected, offset)
        
        for curr_y in range(1, h - 1):
            draw_side_borders(stdscr, curr_y, w)
            
        draw_bottom_border(stdscr, h - 1, w)

        stdscr.refresh()
        
        key = stdscr.getch()
        action = handle_key(key)

        if action == "quit":
            break
        elif action == "down":
            selected += 1
        elif action == "up":
            selected -= 1
        elif action == "sort_cpu":
            sort_mode = "cpu"
        elif action == "sort_mem":
            sort_mode = "mem"
        elif action == "sort_pid":
            sort_mode = "pid"
        elif action == "kill":
            try:
                pid = processes[selected]["pid"]
                kill_process(pid)
            except:
                pass

        selected = max(0, min(selected, len(processes) - 1))
        
        visible_rows = max(1, h - y - 2)
        if selected < offset:
            offset = selected
        elif selected >= offset + visible_rows:
            offset = selected - visible_rows + 1

        time.sleep(0.5)

def run():
    curses.wrapper(app)