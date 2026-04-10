import unittest
from unittest.mock import Mock, patch
from src.core.service import JingdouService
from src.core.config import ConfigManager

class TestJingdouService(unittest.TestCase):
    def setUp(self):
        # 创建配置管理器
        self.config = Mock(spec=ConfigManager)
        self.config.get.side_effect = lambda key, default=None: {
            'log.level': 'info'
        }.get(key, default)
        
        # 模拟配置目录
        import os
        self.config_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    
    def test_run(self):
        """测试服务运行"""
        with patch('src.core.service.AdbController') as mock_adb:
            with patch('src.core.service.UiParser') as mock_ui:
                with patch('src.core.service.CoordinateManager') as mock_coordinate:
                    with patch('src.core.service.NavigationService') as mock_navigation:
                        with patch('src.core.service.TaskExecutor') as mock_task:
                            # 配置模拟对象
                            mock_adb_instance = Mock()
                            mock_adb.return_value = mock_adb_instance
                            mock_adb_instance.check_device.return_value = True
                            
                            mock_ui_instance = Mock()
                            mock_ui.return_value = mock_ui_instance
                            mock_ui_instance.screenshot_dir = '/tmp'
                            mock_ui_instance.get_current_ui.return_value = '<node text="京豆" bounds="[500,800][600,900]"/>'
                            mock_ui_instance.dump_ui.return_value = True
                            mock_ui_instance.pull_file.return_value = True
                            mock_ui_instance.parse_ui_xml.return_value = '<node text="1000 京豆" bounds="[500,800][600,900]"/>'
                            
                            mock_navigation_instance = Mock()
                            mock_navigation.return_value = mock_navigation_instance
                            mock_navigation_instance.navigate_to_jingdou.return_value = True
                            
                            mock_service_instance = Mock()
                            mock_task.return_value = mock_service_instance
                            mock_service_instance.execute_all_tasks.return_value = [
                                {"success": True, "message": "签到成功"},
                                {"success": True, "message": "浏览任务完成"}
                            ]
                            
                            # 创建服务
                            service = JingdouService(self.config_dir)
                            
                            # 测试运行
                            result = service.run()
                            self.assertTrue(result['success'])
                            self.assertEqual(len(result['results']), 2)

if __name__ == '__main__':
    unittest.main()