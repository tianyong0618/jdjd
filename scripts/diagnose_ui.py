#!/usr/bin/env python3
import sys
import os
import re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from skill_jingdou import JingdouSkill

skill = JingdouSkill()
skill.log_level = 'debug'

print("=" * 60)
print("诊断：分析当前京豆页面的所有任务文本")
print("=" * 60)

# 等待稳定
import time
time.sleep(2)

# dump UI
skill.dump_ui_hierarchy(force_refresh=True)
xml_path = os.path.join(skill.screenshot_dir, "window_dump.xml")
skill.pull_file("/sdcard/window_dump.xml", xml_path, force_refresh=True)
xml_content = skill.parse_ui_xml(xml_path, force_refresh=True)

# 查找所有包含"京豆"或"领"的文本节点
pattern = r'<node[^>]*text="([^"]+)"[^>]*bounds="\[(\d+),(\d+)\]\[(\d+),(\d+)\]"[^>]*>'
matches = re.findall(pattern, xml_content)

print(f"\n找到 {len(matches)} 个带bounds的文本节点")
print("\n=== 筛选出的任务相关节点 ===")

task_keywords = ["京豆", "领", "进店", "店铺", "签到", "逛", "活动"]
filtered = []
for text, left, top, right, bottom in matches:
    if any(kw in text for kw in task_keywords):
        bounds = (int(left), int(top), int(right), int(bottom))
        if bounds[0] != 0 or bounds[1] != 0:  # 非[0,0]开头
            center = ((bounds[0] + bounds[2]) // 2, (bounds[1] + bounds[3]) // 2)
            filtered.append((text, bounds, center))
            print(f"文本: '{text}'")
            print(f"  bounds: {bounds}")
            print(f"  center: {center}")
            print()

print(f"\n有效节点数: {len(filtered)}")

# 特别关注几个关键入口
targets = ["京豆游乐园", "免费领388京豆", "逛活动领大额京豆", "进店领豆", "进店", "店铺"]
print("\n=== 检查目标入口 ===")
for target in targets:
    found = [f for f in filtered if target in f[0]]
    if found:
        print(f"✅ 找到 '{target}': {found[0][1]}")
    else:
        print(f"❌ 未找到 '{target}'")
