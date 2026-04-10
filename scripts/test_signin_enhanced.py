#!/usr/bin/env python3
# 单独测试签到功能

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from skill_jingdou import JingdouSkill

def test_signin_only():
    """只测试签到功能"""
    print("=" * 60)
    print("京东签到功能单独测试")
    print("=" * 60)
    
    try:
        # 初始化Skill
        skill = JingdouSkill()
        
        # 检查模拟器和应用状态
        if not skill.check_emulator_status():
            print("❌ 模拟器未运行，尝试启动...")
            if not skill.start_emulator():
                print("❌ 无法启动模拟器")
                return False
        
        # 启动京东应用
        print("🚀 启动京东应用...")
        if not skill.start_jingdong():
            print("❌ 无法启动京东应用")
            return False
        
        # 导航到京豆页面
        print("🧭 导航到京豆页面...")
        if not skill.navigate_to_jingdou():
            print("❌ 无法导航到京豆页面")
            return False
        
        # 执行签到任务
        print("📅 开始执行签到任务...")
        result = skill.run_signin()
        
        print("\n" + "=" * 60)
        if result:
            print("✅ 签到测试成功！")
        else:
            print("❌ 签到测试失败")
        print("=" * 60)
        
        return result
        
    except Exception as e:
        print(f"❌ 测试异常: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = test_signin_only()
    sys.exit(0 if success else 1)
