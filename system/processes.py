import psutil
import os
import signal


def get_processes():

    processes = []

    for p in psutil.process_iter(
        ['pid', 'name', 'cpu_percent', 'memory_percent']
    ):
        try:
            processes.append(p.info)
        except psutil.NoSuchProcess:
            pass

    return processes


def sort_processes(processes, mode):

    if mode == "cpu":
        return sorted(processes, key=lambda p: p.get("cpu_percent") or 0.0, reverse=True)

    if mode == "mem":
        return sorted(processes, key=lambda p: p.get("memory_percent") or 0.0, reverse=True)

    if mode == "pid":
        return sorted(processes, key=lambda p: p.get("pid") or 0)


def kill_process(pid):
    os.kill(pid, signal.SIGTERM)