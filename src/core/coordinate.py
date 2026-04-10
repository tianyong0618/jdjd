import os
import json
import time
from typing import Optional, Tuple, List
from src.core.config import ConfigManager
from src.utils.logger import Logger

class CoordinateManager:
    def __init__(self, config: ConfigManager):
        self.config = config
        self.logger = Logger(
            os.path.join(os.path.dirname(__file__), '../../logs/coordinate.log'),
            config.get('log.level', 'info')
        )
        self.coordinates = self.load_coordinates()
    
    def load_coordinates(self) -> dict:
        coords_path = os.path.join(os.path.dirname(__file__), '../../config/coordinates.json')
        
        if os.path.exists(coords_path):
            try:
                with open(coords_path, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except Exception as e:
                self.logger.warning(f"加载坐标配置失败: {e}")
                return self.get_default_coordinates()
        else:
            return self.get_default_coordinates()
    
    def get_coordinate(self, element_name: str) -> Optional[List[Tuple[int, int]]]:
        coordinates = self.config.get(f'coordinates.{element_name}')
        
        if coordinates:
            return coordinates
        
        if 'navigation' in self.coordinates:
            nav_coords = self.coordinates['navigation'].get(element_name)
            if nav_coords and 'coordinates' in nav_coords:
                return nav_coords['coordinates']
        
        self.logger.warning(f"未找到元素坐标: {element_name}")
        return None
    
    def save_coordinate(self, element_name: str, coordinate: Tuple[int, int]):
        try:
            coords_path = os.path.join(os.path.dirname(__file__), '../../config/coordinates.json')
            
            if os.path.exists(coords_path):
                with open(coords_path, 'r', encoding='utf-8') as f:
                    coords_config = json.load(f)
            else:
                coords_config = self.get_default_coordinates()
            
            if 'success_coordinates' not in coords_config:
                coords_config['success_coordinates'] = {}
            
            coords_config['success_coordinates'][element_name] = {
                'x': coordinate[0],
                'y': coordinate[1],
                'last_used': time.strftime("%Y-%m-%d %H:%M:%S")
            }
            
            with open(coords_path, 'w', encoding='utf-8') as f:
                json.dump(coords_config, f, indent=2, ensure_ascii=False)
            
            self.logger.info(f"成功保存坐标 {coordinate} 到 {element_name}")
        except Exception as e:
            self.logger.warning(f"保存坐标失败: {e}")
    
    def get_default_coordinates(self) -> dict:
        return {
            "navigation": {
                "home_button": {
                    "description": "首页按钮坐标",
                    "coordinates": [[540, 2200], [540, 2250], [540, 2300]]
                },
                "mine_tab": {
                    "description": "我的标签坐标",
                    "coordinates": [[1000, 2200], [1000, 2250], [1000, 2300]]
                },
                "jingdou_entry": {
                    "description": "京豆入口坐标",
                    "coordinates": [[500, 800], [550, 850], [600, 900]]
                }
            }
        }