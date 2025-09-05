import time
import torch

class ComputeTracer:
    def __init__(self):
        self.runs = []

    def start_run(self):
        self.start_time = time.time()
        self.start_vram = torch.cuda.memory_allocated() if torch.cuda.is_available() else 0

    def end_run(self, gpu_name=None):
        end_time = time.time()
        end_vram = torch.cuda.memory_allocated() if torch.cuda.is_available() else 0
        run_info = {
            "time": end_time - self.start_time,
            "vram_peak": end_vram - self.start_vram,
            "gpu": gpu_name
        }
        self.runs.append(run_info)
        return run_info
