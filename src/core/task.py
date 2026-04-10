import os
import time
from typing import Dict, List, Optional
from src.core.adb import AdbController
from src.core.ui import UiParser
from src.core.coordinate import CoordinateManager
from src.core.navigation import NavigationService
from src.core.config import ConfigManager
from src.utils.logger import Logger

class TaskExecutor:
    def __init__(self, adb: AdbController, ui: UiParser, coordinate: CoordinateManager, navigation: NavigationService, config: ConfigManager):
        self.adb = adb
        self.ui = ui
        self.coordinate = coordinate
        self.navigation = navigation
        self.config = config
        self.logger = Logger(
            os.path.join(os.path.dirname(__file__), '../../logs/task.log'),
            config.get('log.level', 'info')
        )
    
    def execute_task(self, task_id: str) -> Dict:
        self.logger.info(f"执行任务: {task_id}")
        
        if not self.navigation.navigate_to_jingdou():
            return {"success": False, "message": "无法导航到京豆页面"}
        
        if task_id == 'signin':
            return self.execute_signin()
        elif task_id == 'browse':
            return self.execute_browse()
        elif task_id == 'games':
            return self.execute_games()
        else:
            return {"success": False, "message": f"未知任务类型: {task_id}"}
    
    def execute_signin(self) -> Dict:
        self.logger.info("执行签到任务")
        
        ui_content = self.ui.get_current_ui()
        
        signin_btn_keywords = ["签到领奖励", "签到", "立即签到"]
        for keyword in signin_btn_keywords:
            signin_btn_bounds = self.ui.find_element_by_text(ui_content, keyword)
            if signin_btn_bounds:
                x = (signin_btn_bounds[0] + signin_btn_bounds[2]) // 2
                y = (signin_btn_bounds[1] + signin_btn_bounds[3]) // 2
                self.adb.execute(["shell", "input", "tap", str(x), str(y)])
                time.sleep(3)
                break
        
        ui_content = self.ui.get_current_ui()
        
        self.logger.info("执行刮卡操作")
        for _ in range(20):
            self.adb.execute(["shell", "input", "tap", "540", "550"])
            time.sleep(0.15)
            self.adb.execute(["shell", "input", "tap", "900", "550"])
            time.sleep(0.15)
            self.adb.execute(["shell", "input", "tap", "720", "700"])
            time.sleep(0.15)
            self.adb.execute(["shell", "input", "tap", "400", "650"])
            time.sleep(0.15)
            self.adb.execute(["shell", "input", "tap", "1000", "650"])
            time.sleep(0.15)
        
        time.sleep(2)
        
        ui_content = self.ui.get_current_ui()
        
        success_keywords = ["获得京豆", "恭喜", "中奖", "刮奖", "成功"]
        for keyword in success_keywords:
            if keyword in ui_content:
                return {"success": True, "message": f"刮卡成功: {keyword}"}
        
        fail_keywords = ["未中奖", "再接再厉", "谢谢参与"]
        for keyword in fail_keywords:
            if keyword in ui_content:
                return {"success": True, "message": f"刮卡未中奖: {keyword}"}
        
        return {"success": True, "message": "签到执行完成"}
    
    def execute_browse(self) -> Dict:
        """执行浏览任务"""
        self.logger.info("执行浏览任务")
        
        # 获取当前UI
        ui_content = self.ui.get_current_ui()
        
        # 查找浏览任务入口
        browse_keywords = ["浏览", "浏览商品", "浏览任务", "任务卡", "全部任务"]
        browse_bounds = None
        for keyword in browse_keywords:
            browse_bounds = self.ui.find_element_by_text(ui_content, keyword)
            if browse_bounds:
                break
        
        if browse_bounds:
            # 点击浏览任务入口
            x = (browse_bounds[0] + browse_bounds[2]) // 2
            y = (browse_bounds[1] + browse_bounds[3]) // 2
            self.adb.execute(["shell", "input", "tap", str(x), str(y)])
            time.sleep(3)
            
            # 执行浏览任务
            for i in range(3):  # 执行3个浏览任务
                ui_content = self.ui.get_current_ui()
                # 查找浏览按钮
                item_bounds = self.ui.find_element_by_text(ui_content, "浏览")
                if item_bounds:
                    # 点击浏览
                    x = (item_bounds[0] + item_bounds[2]) // 2
                    y = (item_bounds[1] + item_bounds[3]) // 2
                    self.adb.execute(["shell", "input", "tap", str(x), str(y)])
                    time.sleep(10)  # 等待浏览完成
                    # 返回上一页
                    self.adb.execute(["shell", "input", "keyevent", "4"])
                    time.sleep(2)
                else:
                    break
            
            self.logger.info("浏览任务执行完成")
            return {"success": True, "message": "浏览任务执行完成"}
        
        self.logger.error("无法找到浏览任务入口")
        return {"success": False, "message": "无法找到浏览任务入口"}
    
    def execute_games(self) -> Dict:
        """执行游戏任务"""
        self.logger.info("执行游戏任务")
        
        # 获取当前UI
        ui_content = self.ui.get_current_ui()
        
        # 查找游戏任务入口
        game_keywords = ["游戏", "小游戏", "游戏任务"]
        game_bounds = None
        for keyword in game_keywords:
            game_bounds = self.ui.find_element_by_text(ui_content, keyword)
            if game_bounds:
                break
        
        if game_bounds:
            # 点击游戏任务入口
            x = (game_bounds[0] + game_bounds[2]) // 2
            y = (game_bounds[1] + game_bounds[3]) // 2
            self.adb.execute(["shell", "input", "tap", str(x), str(y)])
            time.sleep(3)
            
            # 执行游戏任务
            # 这里简化处理，实际需要根据具体游戏进行适配
            time.sleep(5)
            # 返回上一页
            self.adb.execute(["shell", "input", "keyevent", "4"])
            time.sleep(2)
            
            self.logger.info("游戏任务执行完成")
            return {"success": True, "message": "游戏任务执行完成"}
        
        self.logger.error("无法找到游戏任务入口")
        return {"success": False, "message": "无法找到游戏任务入口"}
    
    def execute_all_tasks(self) -> List[Dict]:
        results = []
        
        tasks = self.config.get('tasks', {})
        
        for task_id, task_config in tasks.items():
            if task_config.get('enabled', False):
                result = self.execute_task(task_id)
                results.append({"task_id": task_id, **result})
                time.sleep(self.config.get('sleep_times.task_wait', 5))
        
        return results