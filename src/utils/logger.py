import os
import time
from typing import Optional

class Logger:
    def __init__(self, log_file: str, log_level: str = 'info'):
        self.log_file = log_file
        self.log_level = log_level
        self.log_levels = {
            'debug': 0,
            'info': 1,
            'warning': 2,
            'error': 3
        }
        
        os.makedirs(os.path.dirname(log_file), exist_ok=True)
    
    def log(self, level: str, message: str):
        if self.log_levels.get(level, 1) >= self.log_levels.get(self.log_level, 1):
            timestamp = time.strftime("%Y-%m-%d %H:%M:%S")
            log_message = f"[{timestamp}] [{level.upper()}] {message}"
            print(log_message)
            
            try:
                with open(self.log_file, "a", encoding="utf-8") as f:
                    f.write(log_message + "\n")
            except Exception as e:
                print(f"写入日志文件失败: {e}")
    
    def debug(self, message: str):
        self.log('debug', message)
    
    def info(self, message: str):
        self.log('info', message)
    
    def warning(self, message: str):
        self.log('warning', message)
    
    def error(self, message: str):
        self.log('error', message)