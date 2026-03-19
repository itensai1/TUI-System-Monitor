import psutil

def cpu_total():
    return psutil.cpu_percent(interval=None)

def cpu_per_core():
    return psutil.cpu_percent(interval=None, percpu=True)