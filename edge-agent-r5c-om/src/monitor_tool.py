import psutil
import subprocess
import json
import os

def get_system_metrics():
    mem = psutil.virtual_memory()
    emmc_life = "Unknown"
    if os.path.exists("/sys/block/mmcblk0/device/life_time"):
        with open("/sys/block/mmcblk0/device/life_time", "r") as f:
            emmc_life = f.read().strip()
    return {"memory_percent": mem.percent, "emmc_life": emmc_life}

if __name__ == "__main__":
    print(json.dumps(get_system_metrics()))
