import os
import time
import re
from typing import Optional, Tuple
from src.core.adb import AdbController
from src.core.config import ConfigManager
from src.utils.logger import Logger

class UiParser:
    def __init__(self, adb: AdbController, config: ConfigManager):
        self.adb = adb
        self.config = config
        self.logger = Logger(
            os.path.join(os.path.dirname(__file__), '../../logs/ui.log'),
            config.get('log.level', 'info')
        )
        
        screenshot_dir = config.get('general.screenshot_dir', '../screenshots')
        self.screenshot_dir = os.path.join(os.path.dirname(__file__), '../../', screenshot_dir)
        os.makedirs(self.screenshot_dir, exist_ok=True)
    
    def dump_ui(self, output_file: str = "/sdcard/window_dump.xml") -> bool:
        self.logger.info(f"导出UI层级到: {output_file}")
        result = self.adb.execute(["shell", "uiautomator", "dump", output_file])
        
        if result:
            time.sleep(self.config.get('sleep_times.ui_dump', 1))
            return True
        return False
    
    def pull_file(self, remote_path: str, local_path: str) -> bool:
        self.logger.info(f"从设备拉取文件: {remote_path} -> {local_path}")
        result = self.adb.execute(["pull", remote_path, local_path])
        return result is not None
    
    def parse_ui_xml(self, xml_path: str) -> Optional[str]:
        if not os.path.exists(xml_path):
            self.logger.warning(f"XML文件不存在: {xml_path}")
            return None
        
        try:
            with open(xml_path, 'r', encoding='utf-8') as f:
                content = f.read()
            self.logger.info(f"解析XML文件: {xml_path}")
            return content
        except Exception as e:
            self.logger.warning(f"解析XML文件失败: {e}")
            return None
    
    def find_element_by_text(self, xml_content: str, text: str, exact_match: bool = False) -> Optional[Tuple[int, int, int, int]]:
        """智能查找元素，支持精确匹配和包含匹配"""
        try:
            # 首先尝试精确匹配
            if exact_match:
                pattern = r'<node[^>]*text="{}"[^>]*bounds="\[(\d+),(\d+)\]\[(\d+),(\d+)\]"[^>]*>'.format(re.escape(text))
                matches = re.finditer(pattern, xml_content)
                for match in matches:
                    bounds = (int(match.group(1)), int(match.group(2)), int(match.group(3)), int(match.group(4)))
                    if bounds[0] != 0 or bounds[1] != 0 or bounds[2] != 0 or bounds[3] != 0:
                        self.logger.info(f"找到元素 '{text}'，边界: {bounds}")
                        return bounds
            else:
                # 包含匹配
                pattern = r'<node[^>]*text="([^"]*{}[^"]*)"[^>]*bounds="\[(\d+),(\d+)\]\[(\d+),(\d+)\]"[^>]*>'.format(re.escape(text))
                matches = re.finditer(pattern, xml_content)
                for match in matches:
                    bounds = (int(match.group(2)), int(match.group(3)), int(match.group(4)), int(match.group(5)))
                    if bounds[0] != 0 or bounds[1] != 0 or bounds[2] != 0 or bounds[3] != 0:
                        self.logger.info(f"找到元素 '{text}'，边界: {bounds}")
                        return bounds
            
            # 尝试通过content-desc查找
            pattern = r'<node[^>]*content-desc="([^"]*{}[^"]*)"[^>]*bounds="\[(\d+),(\d+)\]\[(\d+),(\d+)\]"[^>]*>'.format(re.escape(text))
            matches = re.finditer(pattern, xml_content)
            for match in matches:
                bounds = (int(match.group(2)), int(match.group(3)), int(match.group(4)), int(match.group(5)))
                if bounds[0] != 0 or bounds[1] != 0 or bounds[2] != 0 or bounds[3] != 0:
                    self.logger.info(f"找到元素 '{text}' (content-desc)，边界: {bounds}")
                    return bounds
            
            self.logger.warning(f"未找到元素: {text}")
            return None
            
        except Exception as e:
            self.logger.error(f"查找元素失败: {e}")
            return None
    
    def get_current_ui(self) -> Optional[str]:
        """获取当前UI层级"""
        self.dump_ui()
        xml_path = os.path.join(self.screenshot_dir, 'window_dump.xml')
        self.pull_file('/sdcard/window_dump.xml', xml_path)
        return self.parse_ui_xml(xml_path)