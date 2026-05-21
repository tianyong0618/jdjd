import os
import subprocess
import platform
import time
from typing import Optional, List
from src.core.config import ConfigManager
from src.utils.logger import Logger

class AdbController:
    def __init__(self, config: ConfigManager):
        self.config = config
        self.logger = Logger(
            os.path.join(os.path.dirname(__file__), '../../logs/adb.log'),
            config.get('log.level', 'info')
        )
        self.adb_path = self.find_adb()
        self.device = self.config.get('general.adb_device', '')
    
    def find_adb(self) -> Optional[str]:
        common_paths = self.config.get('adb.common_paths', [])
        
        for path in common_paths:
            expanded_path = os.path.expanduser(path)
            
            try:
                if os.path.exists(expanded_path):
                    subprocess.run([expanded_path, "--version"], capture_output=True, text=True, check=True)
                    self.logger.info(f"找到ADB工具: {expanded_path}")
                    return expanded_path
            except Exception:
                continue
        
        self.logger.warning("未找到ADB工具")
        return None
    
    def execute(self, command: List[str], capture_output: bool = True) -> Optional[subprocess.CompletedProcess]:
        if not self.adb_path:
            self.logger.error("ADB不可用")
            return None
        
        full_command = [self.adb_path]
        if self.device:
            full_command += ['-s', self.device]
        full_command += command
        
        try:
            self.logger.debug(f"执行ADB命令: {' '.join(full_command)}")
            result = subprocess.run(
                full_command,
                capture_output=capture_output,
                text=True,
                check=False
            )
            if result.returncode != 0:
                self.logger.warning(f"ADB命令返回非0: {result.returncode}, stderr: {result.stderr}")
            return result
        except Exception as e:
            self.logger.error(f"执行ADB命令时发生异常: {e}")
            return None
    
    def check_device(self) -> bool:
        result = self.execute(["devices"])
        
        if result:
            devices = result.stdout.strip().split('\n')[1:]
            running_devices = [device.split('\t')[0] for device in devices if 'device' in device]
            
            if running_devices:
                self.logger.info(f"发现运行中的设备: {running_devices}")
                return True
            else:
                self.logger.info("未发现运行中的设备")
                return False
        else:
            self.logger.error("获取设备列表失败")
            return False
    
    def start_emulator(self) -> bool:
        """启动模拟器"""
        self.logger.info("启动模拟器...")
        try:
            # 查找emulator命令路径
            emulator_path = None
            system = platform.system().lower()
            
            # 从配置中获取对应系统的模拟器路径
            possible_paths = self.config.get('emulator.paths', {}).get(system, [])
            
            for path in possible_paths:
                # 替换{USERNAME}占位符
                if "{USERNAME}" in path:
                    path = path.format(USERNAME=os.getenv("USERNAME", ""))
                
                # 展开~符号
                expanded_path = os.path.expanduser(path)
                if os.path.exists(expanded_path):
                    emulator_path = expanded_path
                    break
            
            if not emulator_path:
                self.logger.error("未找到emulator命令，请确保Android SDK已安装")
                return False
            
            # 获取模拟器名称
            emulator_name = self.config.get('general.emulator_name', 'daka')
            
            # 启动模拟器
            self.logger.info(f"使用路径: {emulator_path} 启动模拟器: {emulator_name}")
            # 非阻塞方式启动模拟器
            subprocess.Popen([emulator_path, "-avd", emulator_name])
            self.logger.info("模拟器启动中...")
            
            # 智能等待模拟器启动
            max_wait_time = self.config.get('sleep_times.emulator_start', 30)
            check_interval = 2
            start_time = time.time()
            
            while time.time() - start_time < max_wait_time:
                # 检查模拟器状态
                if self.check_device():
                    self.logger.info("模拟器启动成功！")
                    return True
                # 等待一段时间后再次检查
                time.sleep(check_interval)
                self.logger.info(f"等待模拟器启动... {(time.time() - start_time):.1f}s/{max_wait_time}s")
            
            # 超时后再次检查
            self.logger.info("模拟器启动超时，最终检查...")
            return self.check_device()
        except Exception as e:
            self.logger.error(f"启动模拟器失败: {e}")
            return False