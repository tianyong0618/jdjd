import os
import json
from typing import Optional, Dict, Any

class ConfigManager:
    def __init__(self, config_dir: str):
        self.config_dir = config_dir
        self.config = self.load_config()
    
    def load_config(self) -> Dict[str, Any]:
        config_path = os.path.join(self.config_dir, 'config.json')
        
        if os.path.exists(config_path):
            try:
                with open(config_path, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except Exception as e:
                print(f"加载配置文件失败: {e}")
                return self.get_default_config()
        else:
            return self.get_default_config()
    
    def get(self, key: str, default: Optional[Any] = None) -> Any:
        keys = key.split('.')
        value = self.config
        
        for k in keys:
            if isinstance(value, dict) and k in value:
                value = value[k]
            else:
                return default
        
        return value
    
    def get_default_config(self) -> Dict[str, Any]:
        return {
            "general": {
                "package_name": "com.jingdong.app.mall",
                "activity_name": "com.jingdong.app.mall.main.MainActivity",
                "emulator_name": "daka",
                "screenshot_dir": "../screenshots"
            },
            "adb": {
                "common_paths": [
                    "adb",
                    "/Users/tianyong/Library/Android/sdk/platform-tools/adb",
                    "~/Library/Android/sdk/platform-tools/adb"
                ]
            },
            "sleep_times": {
                "emulator_start": 30,
                "app_start": 10,
                "ui_dump": 1,
                "page_load": 3,
                "click_wait": 2,
                "task_wait": 5
            },
            "log": {
                "level": "info"
            }
        }