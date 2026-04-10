import unittest
from unittest.mock import Mock, patch
from src.core.task import TaskExecutor
from src.core.adb import AdbController
from src.core.ui import UiParser
from src.core.coordinate import CoordinateManager
from src.core.navigation import NavigationService
from src.core.config import ConfigManager

class TestTaskExecutor(unittest.TestCase):
    def setUp(self):
        # 创建模拟对象
        self.adb = Mock(spec=AdbController)
        self.ui = Mock(spec=UiParser)
        self.coordinate = Mock(spec=CoordinateManager)
        self.navigation = Mock(spec=NavigationService)
        self.config = Mock(spec=ConfigManager)
        
        # 配置模拟对象
        self.config.get.side_effect = lambda key, default=None: {
            'sleep_times.page_load': 3,
            'log.level': 'info'
        }.get(key, default)
        
        # 创建任务执行器
        self.task = TaskExecutor(self.adb, self.ui, self.coordinate, self.navigation, self.config)
    
    def test_execute_signin(self):
        """测试执行签到任务"""
        # 模拟导航成功
        self.navigation.navigate_to_jingdou.return_value = True
        
        # 模拟UI内容 - 第一次获取签到按钮，第二次获取签到成功提示
        def mock_get_current_ui():
            # 第一次调用返回签到按钮
            if not hasattr(mock_get_current_ui, 'called'):
                mock_get_current_ui.called = True
                return '<node text="签到" bounds="[500,500][600,600]"/>'
            # 第二次调用返回签到成功
            else:
                return '<node text="签到成功" bounds="[500,500][600,600]"/>'
        
        self.ui.get_current_ui.side_effect = mock_get_current_ui
        self.ui.find_element_by_text.return_value = (500, 500, 600, 600)
        
        with patch('time.sleep'):
            result = self.task.execute_signin()
            self.assertTrue(result['success'])
            self.assertEqual(result['message'], "签到成功")
    
    def test_execute_browse(self):
        """测试执行浏览任务"""
        # 模拟导航成功
        self.navigation.navigate_to_jingdou.return_value = True
        
        # 模拟UI内容
        browse_ui = '<node text="浏览" bounds="[500,500][600,600]"/>'
        self.ui.get_current_ui.return_value = browse_ui
        self.ui.find_element_by_text.return_value = (500, 500, 600, 600)
        
        with patch('time.sleep'):
            result = self.task.execute_browse()
            self.assertTrue(result['success'])
            self.assertEqual(result['message'], "浏览任务执行完成")

if __name__ == '__main__':
    unittest.main()