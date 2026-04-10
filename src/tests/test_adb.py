import unittest
from unittest.mock import Mock, patch
from src.core.adb import AdbController
from src.core.config import ConfigManager

class TestAdbController(unittest.TestCase):
    def setUp(self):
        # 创建配置管理器
        self.config = Mock(spec=ConfigManager)
        self.config.get.side_effect = lambda key, default=None: {
            'adb.common_paths': ['adb'],
            'general.emulator_name': 'daka',
            'emulator.paths': {
                'darwin': ['~/Library/Android/sdk/emulator/emulator'],
                'windows': ['C:\\Users\\User\\AppData\\Local\\Android\\Sdk\\emulator\\emulator.exe'],
                'linux': ['~/Android/Sdk/emulator/emulator']
            },
            'sleep_times.emulator_start': 30,
            'log.level': 'info'
        }.get(key, default)
        
        # 创建ADB控制器
        self.adb = AdbController(self.config)
    
    def test_find_adb(self):
        """测试ADB工具查找"""
        with patch('os.path.exists', return_value=True):
            with patch('subprocess.run', return_value=Mock(stdout='Android Debug Bridge version 1.0.41')):
                adb_path = self.adb.find_adb()
                self.assertIsNotNone(adb_path)
    
    def test_check_device(self):
        """测试设备状态检查"""
        with patch.object(self.adb, 'execute', return_value=Mock(stdout='List of devices attached\nemulator-5554\tdevice')):
            result = self.adb.check_device()
            self.assertTrue(result)
    
    def test_start_emulator(self):
        """测试模拟器启动"""
        with patch('os.path.exists', return_value=True):
            with patch('subprocess.Popen'):
                with patch.object(self.adb, 'check_device', side_effect=[False, True]):
                    with patch('time.sleep'):
                        result = self.adb.start_emulator()
                        self.assertTrue(result)

if __name__ == '__main__':
    unittest.main()