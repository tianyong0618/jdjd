#!/usr/bin/env python3
"""
京东签到快速测试脚本
用于单独测试签到功能，方便调试
"""
import sys
import os
import time

# 添加scripts目录到路径
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'scripts'))

from scripts.skill_jingdou import JingdouSkill

def test_signin_only():
    """只测试签到功能"""
    print("=" * 60)
    print("🔍 京东签到功能专项测试")
    print("=" * 60)
    
    skill = JingdouSkill()
    
    # 1. 检查模拟器
    print("\n1️⃣ 检查模拟器状态...")
    if not skill.check_emulator_status():
        print("❌ 模拟器未运行，尝试启动...")
        if not skill.start_emulator():
            print("❌ 无法启动模拟器")
            return False
        print("✅ 模拟器已启动")
    else:
        print("✅ 模拟器运行中")
    
    # 2. 启动京东App
    print("\n2️⃣ 启动京东应用...")
    if not skill.start_jingdong():
        print("❌ 无法启动京东应用")
        return False
    print("✅ 京东应用已启动")
    
    # 3. 导航到京豆页面
    print("\n3️⃣ 导航到京豆页面...")
    if not skill.navigate_to_jingdou():
        print("❌ 无法导航到京豆页面")
        return False
    print("✅ 已到达京豆页面")
    
    # 4. 处理弹窗
    print("\n4️⃣ 检查并处理弹窗...")
    skill.handle_popups()
    
    # 5. 截图记录当前状态
    skill.take_screenshot("signin_test_start.png")
    
    # 6. 读取当前UI，分析签到按钮
    print("\n5️⃣ 分析当前页面UI...")
    skill.dump_ui_hierarchy(force_refresh=True)
    xml_path = os.path.join(skill.screenshot_dir, "window_dump.xml")
    skill.pull_file("/sdcard/window_dump.xml", xml_path, force_refresh=True)
    xml_content = skill.parse_ui_xml(xml_path, force_refresh=True)
    
    # 查找可能的签到按钮
    import re
    signin_patterns = [
        r'text="([^"]*签到[^"]*)"',
        r'text="([^"]*领京豆[^"]*)"',
        r'text="([^"]*领取[^"]*)"',
        r'text="(\d+京豆)"',
    ]
    
    print("\n🔎 页面中的相关元素：")
    for pattern in signin_patterns:
        matches = re.findall(pattern, xml_content)
        if matches:
            print(f"   匹配 '{pattern}': {matches[:5]}")  # 只显示前5个
    
    # 7. 执行签到
    print("\n6️⃣ 执行签到操作...")
    success = skill.run_signin()
    
    # 8. 输出结果
    print("\n" + "=" * 60)
    if success:
        print("✅ 签到测试成功！")
    else:
        print("❌ 签到测试失败")
    print("=" * 60)
    
    return success

if __name__ == "__main__":
    try:
        success = test_signin_only()
        sys.exit(0 if success else 1)
    except KeyboardInterrupt:
        print("\n\n⚠️  测试被用户中断")
        sys.exit(130)
    except Exception as e:
        print(f"\n❌ 测试过程出错: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
