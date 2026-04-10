#!/usr/bin/env python3
# 获取当前京豆数量
import os
import sys
import time
import re

# 添加scripts目录到路径
sys.path.append(os.path.join(os.path.dirname(__file__), 'scripts'))

from skill_jingdou import JingdouSkill

if __name__ == "__main__":
    print("开始获取当前京豆数量...")
    
    # 创建技能实例
    skill = JingdouSkill()
    
    # 检查ADB是否可用
    if not skill.check_adb_available():
        print("ADB不可用，无法运行任务")
        sys.exit(1)
    
    # 检查模拟器状态
    if not skill.check_emulator_status():
        print("模拟器未运行，正在启动...")
        if not skill.start_emulator():
            print("无法启动模拟器")
            sys.exit(1)
    
    # 检查ADB是否可用
    if not skill.check_adb_available():
        print("ADB不可用，无法运行任务")
        sys.exit(1)
    
    # 检查模拟器状态
    if not skill.check_emulator_status():
        print("模拟器未运行，正在启动...")
        if not skill.start_emulator():
            print("无法启动模拟器")
            sys.exit(1)
    
    # 强制停止应用，确保从干净状态开始
    print("强制停止应用，确保干净启动...")
    try:
        skill.execute_adb_command(["shell", "am", "force-stop", skill.package_name], check=False)
        time.sleep(2)
    except Exception as e:
        print(f"强制停止应用时出错: {e}")
    
    # 尝试解锁屏幕（如果锁屏）
    print("尝试解锁屏幕...")
    try:
        skill.execute_adb_command(["shell", "input", "keyevent", "82"])
        time.sleep(1)
        # 按回车键确认解锁
        skill.execute_adb_command(["shell", "input", "keyevent", "66"])
        time.sleep(1)
    except Exception as e:
        print(f"解锁屏幕时出错: {e}")
    
    # 使用monkey命令启动应用（最可靠的方法）
    print("使用monkey命令启动应用...")
    try:
        result = skill.execute_adb_command(["shell", "monkey", "-p", skill.package_name, "-c", "android.intent.category.LAUNCHER", "1"], check=False)
        print(f"启动命令输出: {result.stdout if result else '无输出'}")
    except Exception as e:
        print(f"启动应用时出错: {e}")
    
    # 等待应用启动
    print("等待应用启动...")
    time.sleep(10)
    
    # 清除缓存，确保获取最新的UI层级
    print("清除缓存...")
    skill.clear_cache()
    
    # 导出UI层级
    print("导出UI层级...")
    skill.dump_ui_hierarchy()
    
    # 拉取文件到本地
    xml_path = os.path.join(skill.screenshot_dir, "security_check.xml")
    print(f"拉取文件到本地: {xml_path}")
    skill.pull_file("/sdcard/window_dump.xml", xml_path, force_refresh=True)
    
    # 直接读取文件内容，不使用缓存
    print("读取XML文件内容...")
    with open(xml_path, 'r', encoding='utf-8') as f:
        xml_content = f.read()
    
    # 打印XML内容的一部分以帮助调试
    print("XML内容片段:")
    print(xml_content[:1000])
    
    # 检查是否有安全验证
    if "京东验证" in xml_content or "安全验证" in xml_content:
        print("检测到安全验证页面")
        # 直接使用坐标点击快速验证按钮（基于XML中的bounds）
        # 从XML中可以看到快速验证按钮的bounds是[61,1241][1378,1425]
        verify_center = [(61 + 1378) // 2, (1241 + 1425) // 2]
        
        # 多次尝试点击
        for i in range(3):
            print(f"尝试点击快速验证按钮 {i+1}/3，坐标: {verify_center}")
            # 直接使用ADB命令点击
            skill.execute_adb_command(["shell", "input", "tap", str(verify_center[0]), str(verify_center[1])])
            time.sleep(3)
            
            # 处理可能的弹窗
            skill.handle_popups()
            
            # 再次检查是否还有安全验证
            skill.clear_cache()
            skill.dump_ui_hierarchy()
            skill.pull_file("/sdcard/window_dump.xml", xml_path, force_refresh=True)
            # 直接读取文件内容，不使用缓存
            with open(xml_path, 'r', encoding='utf-8') as f:
                new_xml_content = f.read()
            
            # 打印新的XML内容片段
            print(f"点击后 {i+1} XML内容片段:")
            print(new_xml_content[:500])
            
            if "京东验证" not in new_xml_content and "安全验证" not in new_xml_content:
                print("安全验证已通过")
                break
            else:
                print("安全验证仍未通过")
        
        # 尝试滑动验证（如果有）
        print("尝试滑动验证...")
        # 模拟从左到右滑动
        skill.execute_adb_command(["shell", "input", "swipe", "200", "1500", "1200", "1500", "1000"])
        time.sleep(3)
        
        # 再次检查
        skill.clear_cache()
        skill.dump_ui_hierarchy()
        skill.pull_file("/sdcard/window_dump.xml", xml_path, force_refresh=True)
        with open(xml_path, 'r', encoding='utf-8') as f:
            new_xml_content = f.read()
        if "京东验证" not in new_xml_content and "安全验证" not in new_xml_content:
            print("安全验证已通过")
        else:
            # 尝试返回按钮
            print("尝试点击返回按钮...")
            skill.execute_adb_command(["shell", "input", "keyevent", "4"])
            time.sleep(3)
            
            # 再次检查
            skill.clear_cache()
            skill.dump_ui_hierarchy()
            skill.pull_file("/sdcard/window_dump.xml", xml_path, force_refresh=True)
            with open(xml_path, 'r', encoding='utf-8') as f:
                new_xml_content = f.read()
            if "京东验证" not in new_xml_content and "安全验证" not in new_xml_content:
                print("安全验证已通过")
            else:
                print("无法通过安全验证，可能需要人工验证")
                # 截图保存验证页面
                skill.take_screenshot("security_verification.png")
                print("请手动完成安全验证，然后重新运行脚本")
    else:
        print("未检测到安全验证页面")
    
    # 然后确保回到首页
    print("确保回到首页...")
    skill.navigate_to_home()
    
    # 处理可能的弹窗
    skill.handle_popups()
    
    # 再次检查首页状态
    print("再次检查首页状态...")
    skill.dump_ui_hierarchy()
    xml_path = os.path.join(skill.screenshot_dir, "home_check.xml")
    skill.pull_file("/sdcard/window_dump.xml", xml_path, force_refresh=True)
    xml_content = skill.parse_ui_xml(xml_path)
    
    # 检查是否在首页
    home_texts = ["京东", "首页", "搜索", "分类", "购物车", "我的"]
    home_found = any(text in xml_content for text in home_texts)
    print(f"首页检测结果: {'是' if home_found else '否'}")
    
    # 截图记录首页状态
    home_screenshot = skill.take_screenshot("home_page_before_mine.png")
    print(f"首页截图已保存: {home_screenshot}")
    
    # 现在点击"我的"按钮
    print("点击我的按钮...")
    
    # 首先确保回到首页
    print("确保回到首页...")
    skill.navigate_to_home()
    
    # 等待页面完全加载
    time.sleep(5)
    
    # 清除缓存，确保获取最新的UI层级
    skill.clear_cache()
    
    # 导出UI层级，检查首页状态
    skill.dump_ui_hierarchy()
    xml_path = os.path.join(skill.screenshot_dir, "home_check.xml")
    skill.pull_file("/sdcard/window_dump.xml", xml_path, force_refresh=True)
    
    # 直接读取文件内容，不使用缓存
    with open(xml_path, 'r', encoding='utf-8') as f:
        home_xml_content = f.read()
    
    # 打印首页XML内容的一部分以帮助调试
    print("首页XML内容片段:")
    print(home_xml_content[:1000])
    
    # 截图记录首页状态
    home_screenshot = skill.take_screenshot("home_page_before_mine.png")
    print(f"首页截图已保存: {home_screenshot}")
    
    # 尝试通过文字查找"我的"按钮
    print("尝试通过文字查找我的按钮...")
    mine_bounds = skill.wait_for_element("我的", timeout=15, interval=1)
    if mine_bounds:
        print("通过文字找到我的按钮")
        center = skill.get_element_center(mine_bounds)
        if center:
            print(f"点击我的按钮，坐标: {center}")
            skill.click_coordinate(center[0], center[1])
    else:
        # 如果找不到文字，使用直接的ADB命令点击底部导航栏的"我的"按钮
        print("通过文字找不到我的按钮，使用直接ADB命令点击")
        
        # 底部导航栏有5个按钮，"我的"在最右边
        # 尝试使用绝对坐标，基于常见的1440x2560分辨率
        # 底部导航栏高度约为84，位于屏幕底部
        
        # 直接尝试底部导航栏最右侧的位置
        # 5个按钮，每个按钮宽度约为288
        # 最右侧按钮的中心位置
        possible_coords = [
            (1300, 2480),  # 右侧中间位置，更靠近底部
            (1350, 2480),  # 更右侧位置，更靠近底部
            (1250, 2480),  # 右侧偏左位置，更靠近底部
            (1300, 2500),  # 右侧中间位置，底部边缘
            (1300, 2460),  # 右侧中间位置，稍微靠上
        ]
        
        for i, (x, y) in enumerate(possible_coords):
            print(f"尝试坐标 {i+1}: ({x}, {y})")
            # 直接使用ADB命令点击
            skill.execute_adb_command(["shell", "input", "tap", str(x), str(y)])
            time.sleep(3)
            
            # 检查是否进入了我的页面
            skill.clear_cache()
            skill.dump_ui_hierarchy()
            xml_path = os.path.join(skill.screenshot_dir, f"check_mine_{i+1}.xml")
            skill.pull_file("/sdcard/window_dump.xml", xml_path, force_refresh=True)
            
            # 直接读取文件内容，不使用缓存
            with open(xml_path, 'r', encoding='utf-8') as f:
                mine_xml_content = f.read()
            
            # 打印我的页面XML内容的一部分以帮助调试
            print(f"我的页面 {i+1} XML内容片段:")
            print(mine_xml_content[:500])
            
            # 检查是否进入了我的页面
            if "我的" in mine_xml_content or "京豆" in mine_xml_content:
                print("成功进入我的页面")
                # 截图记录我的页面状态
                mine_screenshot = skill.take_screenshot("my_page.png")
                print(f"我的页面截图已保存: {mine_screenshot}")
                break
            elif "品质优选" in mine_xml_content:
                print("进入了品质优选页面，继续尝试其他坐标")
                # 截图记录错误页面状态
                error_screenshot = skill.take_screenshot(f"error_page_{i+1}.png")
                print(f"错误页面截图已保存: {error_screenshot}")
                # 回到首页重新尝试
                skill.navigate_to_home()
                time.sleep(3)
            else:
                print("未进入目标页面，继续尝试其他坐标")
                # 截图记录当前页面状态
                current_screenshot = skill.take_screenshot(f"current_page_{i+1}.png")
                print(f"当前页面截图已保存: {current_screenshot}")
    
    # 等待页面加载
    print("等待我的页面加载...")
    time.sleep(5)
    
    # 导出UI层级以确认当前页面
    skill.dump_ui_hierarchy()
    xml_path = os.path.join(skill.screenshot_dir, "my_page.xml")
    skill.pull_file("/sdcard/window_dump.xml", xml_path)
    xml_content = skill.parse_ui_xml(xml_path)
    print("当前页面XML内容片段:")
    print(xml_content[:500])
    
    # 处理弹窗
    skill.handle_popups()
    
    # 截图记录当前状态
    screenshot_path = skill.take_screenshot("my_page.png")
    print(f"截图已保存: {screenshot_path}")
    
    # 导出UI层级
    skill.dump_ui_hierarchy()
    xml_path = os.path.join(skill.screenshot_dir, "window_dump.xml")
    skill.pull_file("/sdcard/window_dump.xml", xml_path)
    xml_content = skill.parse_ui_xml(xml_path)
    
    # 查找京豆数量
    print("查找京豆数量...")
    # 从XML中查找京豆相关元素
    bean_count = None
    
    # 尝试通过文本查找
    patterns = [
        r'京豆.*?(\d+)',
        r'(\d+).*?京豆',
        r'京豆[^>]*?bounds="\[\d+,\d+\]\[\d+,\d+\]"*?text="(\d+)"*?',
        r'text="(\d+)"[^>]*?京豆'
    ]
    
    for pattern in patterns:
        matches = re.findall(pattern, xml_content, re.DOTALL)
        if matches:
            bean_count = matches[0]
            break
    
    if bean_count:
        print(f"✅ 当前京豆数量: {bean_count}")
    else:
        print("❌ 未找到京豆数量")
        # 打印XML内容的一部分以帮助调试
        print("\nXML内容片段:")
        print(xml_content[:2000])
    
    print("\n获取京豆数量完成！")
