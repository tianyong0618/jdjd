#!/usr/bin/env python3
# 直接测试签到功能

import sys
import os
import time

# 添加脚本目录到路径
sys.path.insert(0, '/Users/tianyong/skills/jdjd/scripts')

from skill_jingdou import JingdouSkill

def test_signin():
    """测试签到"""
    print("=" * 60)
    print("京东签到功能测试")
    print("=" * 60)
    
    try:
        skill = JingdouSkill()
        
        # 1. 检查模拟器
        print("1. 检查模拟器状态...")
        if not skill.check_emulator_status():
            print("   模拟器未运行，尝试启动...")
            if not skill.start_emulator():
                print("   ❌ 启动模拟器失败")
                return False
            print("   ✅ 模拟器已启动")
        else:
            print("   ✅ 模拟器运行中")
        
        # 2. 启动京东
        print("2. 启动京东应用...")
        if not skill.start_jingdong():
            print("   ❌ 启动京东失败")
            return False
        print("   ✅ 京东应用已启动")
        
        # 3. 导航到京豆页面
        print("3. 导航到京豆页面...")
        if not skill.navigate_to_jingdou():
            print("   ❌ 导航失败")
            return False
        print("   ✅ 已在京豆页面")
        
        # 4. 执行签到
        print("4. 执行签到任务...")
        result = skill.run_signin()
        
        print("\n" + "=" * 60)
        if result:
            print("✅ 签到成功！")
        else:
            print("❌ 签到失败")
        print("=" * 60)
        
        return result
        
    except Exception as e:
        print(f"❌ 测试异常: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = test_signin()
    sys.exit(0 if success else 1)
