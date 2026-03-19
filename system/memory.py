import psutil

def memory_info():
    mem = psutil.virtual_memory()

    return {
        "total": mem.total,
        "used": mem.used,
        "percent": mem.percent
    }