import os
import time
from typing import Optional, Tuple
from src.core.adb import AdbController
from src.core.ui import UiParser
from src.core.coordinate import CoordinateManager
from src.core.config import ConfigManager
from src.utils.logger import Logger

class NavigationService:
    def __init__(self, adb: AdbController, ui: UiParser, coordinate: CoordinateManager, config: ConfigManager):
        self.adb = adb
        self.ui = ui
        self.coordinate = coordinate
        self.config = config
        self.logger = Logger(
            os.path.join(os.path.dirname(__file__), '../../logs/navigation.log'),
            config.get('log.level', 'info')
        )
    
    def start_jingdong_app(self) -> bool:
        package_name = self.config.get('general.package_name')
        activity_name = self.config.get('general.activity_name', f'{package_name}/.main.MainActivity')
        
        self.logger.info("启动京东应用")
        
        self.adb.execute(["shell", "am", "force-stop", "com.android.browser"])
        self.adb.execute(["shell", "am", "force-stop", "com.android.launcher"])
        self.adb.execute(["shell", "am", "force-stop", package_name])
        time.sleep(2)
        
        self.logger.info("使用monkey启动京东应用")
        self.adb.execute(["shell", "monkey", "-p", package_name, "-c", "android.intent.category.LAUNCHER", "1"])
        time.sleep(self.config.get('sleep_times.app_start', 15))
        
        for i in range(5):
            result = self.adb.execute(["shell", "dumpsys", "activity", "activities"])
            if result and package_name in result.stdout:
                if 'com.android.browser' not in result.stdout[:1000]:
                    self.logger.info("京东应用已成功启动并在前台运行")
                    return True
            time.sleep(2)
        
        self.logger.error("京东应用启动失败或不在前台")
        return False
    
    def navigate_to_mine(self) -> bool:
        self.logger.info("导航到我的页面")
        self.logger.info("导航到我的页面")
        
        # 获取当前UI
        ui_content = self.ui.get_current_ui()
        
        # 查找"我的"标签
        mine_bounds = self.ui.find_element_by_text(ui_content, "我的")
        if mine_bounds:
            x = (mine_bounds[0] + mine_bounds[2]) // 2
            y = (mine_bounds[1] + mine_bounds[3]) // 2
            self.adb.execute(["shell", "input", "tap", str(x), str(y)])
            time.sleep(self.config.get('sleep_times.page_load', 3))
            return True
        
        # 尝试使用坐标点击
        mine_coords = self.coordinate.get_coordinate('mine_tab')
        if mine_coords:
            for coord in mine_coords:
                self.adb.execute(["shell", "input", "tap", str(coord[0]), str(coord[1])])
                time.sleep(self.config.get('sleep_times.click_wait', 2))
                return True
        
        self.logger.error("无法导航到我的页面")
        return False
    
    def detect_current_page(self) -> str:
        ui_content = self.ui.get_current_ui()
        if not ui_content:
            return "unknown"
        
        if '京东验证' in ui_content or '安全验证' in ui_content:
            return "verify"
        
        if "权益中心" in ui_content:
            return "rights"
        
        if "京豆" in ui_content and ("签到" in ui_content or "刮卡" in ui_content):
            return "jingdou"
        elif "我的" in ui_content and "京豆" in ui_content:
            return "mine"
        elif "首页" in ui_content or "京东" in ui_content:
            return "home"
        else:
            return "other"
    
    def find_jingdou_entry(self) -> Optional[Tuple[int, int, int, int]]:
        ui_content = self.ui.get_current_ui()
        
        keywords = ["每日签到开盲盒", "签到领奖励", "京豆中心", "我的京豆"]
        for keyword in keywords:
            bounds = self.ui.find_element_by_text(ui_content, keyword)
            if bounds:
                return bounds
        
        mine_keywords = ["签到赚话费", "去领取"]
        for keyword in mine_keywords:
            bounds = self.ui.find_element_by_text(ui_content, keyword)
            if bounds:
                return bounds
        
        return (650, 850, 790, 1050)
    
    def navigate_to_jingdou(self) -> bool:
        if not self.start_jingdong_app():
            return False
        
        self.logger.info("开始导航到京豆页面")
        
        self.handle_popups()
        
        current_page = self.detect_current_page()
        self.logger.info(f"当前页面: {current_page}")
        
        if current_page == "verify":
            self.logger.info("检测到安全验证页面，返回首页重试")
            self.adb.execute(["shell", "input", "keyevent", "3"])
            time.sleep(3)
            current_page = self.detect_current_page()
        
        if current_page == "rights":
            self.logger.info("已在权益中心页面")
            return True
        
        if current_page == "jingdou":
            self.logger.info("已在京豆页面，无需导航")
            return True
        elif current_page == "mine":
            self.logger.info("在我的页面，导航到权益中心签到")
            return self.navigate_to_signin_from_mine()
        elif current_page == "home":
            self.logger.info("在首页，导航到我的页面")
            if self.navigate_to_mine():
                return self.navigate_to_signin_from_mine()
        else:
            self.logger.info("在其他页面，返回首页")
            self.adb.execute(["shell", "input", "keyevent", "3"])
            time.sleep(2)
            if self.navigate_to_mine():
                return self.navigate_to_signin_from_mine()
        
        self.logger.error("无法导航到京豆页面")
        return False
    
    def navigate_to_signin_from_mine(self) -> bool:
        ui_content = self.ui.get_current_ui()
        
        if '验证' in ui_content or '安全' in ui_content:
            self.logger.warning("检测到安全验证页面，返回首页重试")
            self.adb.execute(["shell", "input", "keyevent", "3"])
            time.sleep(2)
            self.adb.execute(["shell", "input", "keyevent", "3"])
            time.sleep(2)
            return False
        
        more_bounds = self.ui.find_element_by_text(ui_content, "更多")
        if not more_bounds:
            more_bounds = (1300, 200, 1400, 300)
        
        x = (more_bounds[0] + more_bounds[2]) // 2
        y = (more_bounds[1] + more_bounds[3]) // 2
        self.adb.execute(["shell", "input", "tap", str(x), str(y)])
        time.sleep(3)
        
        ui_content = self.ui.get_current_ui()
        
        if '验证' in ui_content or '安全' in ui_content:
            self.logger.warning("检测到安全验证页面，返回首页重试")
            self.adb.execute(["shell", "input", "keyevent", "3"])
            time.sleep(2)
            self.adb.execute(["shell", "input", "keyevent", "3"])
            time.sleep(2)
            return False
        
        signin_card_keywords = ["签到领奖励", "签到", "立即签到"]
        for keyword in signin_card_keywords:
            signin_bounds = self.ui.find_element_by_text(ui_content, keyword)
            if signin_bounds:
                x = (signin_bounds[0] + signin_bounds[2]) // 2
                y = (signin_bounds[1] + signin_bounds[3]) // 2
                self.adb.execute(["shell", "input", "tap", str(x), str(y)])
                time.sleep(3)
                return True
        
        self.adb.execute(["shell", "input", "tap", "720", "550"])
        time.sleep(3)
        
        return True
        
        self.logger.info("开始导航到京豆页面")
        
        # 处理弹窗
        self.handle_popups()
        
        # 检测当前页面
        current_page = self.detect_current_page()
        self.logger.info(f"当前页面: {current_page}")
        
        if current_page == "jingdou":
            self.logger.info("已在京豆页面，无需导航")
            return True
        elif current_page == "mine":
            self.logger.info("在我的页面，直接导航到京豆页面")
            # 查找并点击京豆入口
            jingdou_bounds = self.find_jingdou_entry()
            if jingdou_bounds:
                x = (jingdou_bounds[0] + jingdou_bounds[2]) // 2
                y = (jingdou_bounds[1] + jingdou_bounds[3]) // 2
                self.adb.execute(["shell", "input", "tap", str(x), str(y)])
                time.sleep(self.config.get('sleep_times.page_load', 3))
                return True
        elif current_page == "home":
            self.logger.info("在首页，导航到我的页面")
            if self.navigate_to_mine():
                # 查找并点击京豆入口
                jingdou_bounds = self.find_jingdou_entry()
                if jingdou_bounds:
                    x = (jingdou_bounds[0] + jingdou_bounds[2]) // 2
                    y = (jingdou_bounds[1] + jingdou_bounds[3]) // 2
                    self.adb.execute(["shell", "input", "tap", str(x), str(y)])
                    time.sleep(self.config.get('sleep_times.page_load', 3))
                    return True
        else:
            self.logger.info("在其他页面，返回首页")
            # 返回首页
            self.adb.execute(["shell", "input", "keyevent", "3"])
            time.sleep(2)
            if self.navigate_to_mine():
                # 查找并点击京豆入口
                jingdou_bounds = self.find_jingdou_entry()
                if jingdou_bounds:
                    x = (jingdou_bounds[0] + jingdou_bounds[2]) // 2
                    y = (jingdou_bounds[1] + jingdou_bounds[3]) // 2
                    self.adb.execute(["shell", "input", "tap", str(x), str(y)])
                    time.sleep(self.config.get('sleep_times.page_load', 3))
                    return True
        
        self.logger.error("无法导航到京豆页面")
        return False
    
    def handle_popups(self):
        self.logger.info("处理弹窗")
        
        ui_content = self.ui.get_current_ui()
        
        if ui_content:
            if '京东验证' in ui_content or '安全验证' in ui_content:
                self.logger.info("检测到安全验证页面，点击快速验证")
                verify_bounds = self.ui.find_element_by_text(ui_content, "快速验证")
                if verify_bounds:
                    x = (verify_bounds[0] + verify_bounds[2]) // 2
                    y = (verify_bounds[1] + verify_bounds[3]) // 2
                    self.adb.execute(["shell", "input", "tap", str(x), str(y)])
                    time.sleep(5)
                    return
                else:
                    self.adb.execute(["shell", "input", "keyevent", "4"])
                    time.sleep(2)
                    return
            
            verify_bounds = self.ui.find_element_by_text(ui_content, "快速验证")
            if verify_bounds:
                x = (verify_bounds[0] + verify_bounds[2]) // 2
                y = (verify_bounds[1] + verify_bounds[3]) // 2
                self.adb.execute(["shell", "input", "tap", str(x), str(y)])
                time.sleep(self.config.get('sleep_times.click_wait', 2))
            
            popup_texts = ['关闭', '取消', '确定', '跳过', '暂不开启', '以后再说']
            
            for text in popup_texts:
                bounds = self.ui.find_element_by_text(ui_content, text)
                if bounds:
                    x = (bounds[0] + bounds[2]) // 2
                    y = (bounds[1] + bounds[3]) // 2
                    self.adb.execute(["shell", "input", "tap", str(x), str(y)])
                    time.sleep(self.config.get('sleep_times.click_wait', 2))