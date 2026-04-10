#!/usr/bin/env python3
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from skill_jingdou import JingdouSkill

skill = JingdouSkill()
skill.log_level = 'debug'  # 设置详细日志

print("=" * 50)
print("测试 UI 查找功能")
print("=" * 50)

# 等待设备就绪
print("等待设备...")
import time
time.sleep(2)

# 尝试 dump UI
print("正在 dump UI hierarchy...")
skill.dump_ui_hierarchy(force_refresh=True)
time.sleep(1)

# 尝试查找几个关键元素
test_texts = ["签到", "领京豆", "京豆", "进店"]
for text in test_texts:
    print(f"\n查找文本: '{text}'")
    bounds = skill.wait_for_element(text, timeout=5, interval=0.5)
    if bounds:
        center = skill.get_element_center(bounds)
        print(f"  找到! bounds={bounds}, center={center}")
    else:
        print(f"  未找到")

print("\n测试完成")
