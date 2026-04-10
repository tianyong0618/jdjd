import unittest
from unittest.mock import Mock, patch
from src.core.navigation import NavigationService
from src.core.adb import AdbController
from src.core.ui import UiParser
from src.core.coordinate import CoordinateManager
from src.core.config import ConfigManager

class TestNavigationService(unittest.TestCase):
    def setUp(self):
        # 创建模拟对象
        self.adb = Mock(spec=AdbController)
        self.ui = Mock(spec=UiParser)
        self.coordinate = Mock(spec=CoordinateManager)
        self.config = Mock(spec=ConfigManager)
        
        # 配置模拟对象
        self.config.get.side_effect = lambda key, default=None: {
            'general.package_name': 'com.jingdong.app.mall',
            'general.activity_name': 'com.jingdong.app.mall.main.MainActivity',
            'sleep_times.app_start': 10,
            'sleep_times.page_load': 3,
            'sleep_times.click_wait': 2,
            'log.level': 'info'
        }.get(key, default)
        
        # 创建导航服务
        self.navigation = NavigationService(self.adb, self.ui, self.coordinate, self.config)
    
    def test_start_jingdong_app(self):
        """测试启动京东应用"""
        with patch('time.sleep'):
            result = self.navigation.start_jingdong_app()
            self.assertTrue(result)
            self.adb.execute.assert_called_with(["shell", "am", "start", "-n", "com.jingdong.app.mall/com.jingdong.app.mall.main.MainActivity"])
    
    def test_navigate_to_mine(self):
        """测试导航到我的页面"""
        # 模拟UI内容
        ui_content = '<node text="我的" bounds="[1000,2200][1100,2300]"/>'
        self.ui.get_current_ui.return_value = ui_content
        self.ui.find_element_by_text.return_value = (1000, 2200, 1100, 2300)
        
        with patch('time.sleep'):
            result = self.navigation.navigate_to_mine()
            self.assertTrue(result)
            self.ui.find_element_by_text.assert_called_with(ui_content, "我的")
            self.adb.execute.assert_called_with(["shell", "input", "tap", "1050", "2250"])
    
    def test_find_jingdou_entry(self):
        """测试查找京豆入口"""
        # 模拟UI内容
        ui_content = '<node text="京豆" bounds="[500,800][600,900]"/>'
        self.ui.get_current_ui.return_value = ui_content
        self.ui.find_element_by_text.return_value = (500, 800, 600, 900)
        
        bounds = self.navigation.find_jingdou_entry()
        self.assertEqual(bounds, (500, 800, 600, 900))

if __name__ == '__main__':
    unittest.main()