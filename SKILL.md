---
name: jd-jingdou-skill
description: 自动执行京东App的赚京豆任务，包括签到、浏览、游戏等，支持与checkin-skill共用daka模拟器实例，自动安装京东App
---

# 京东赚京豆Skill

## 功能描述

本Skill提供一站式的京东京豆赚取解决方案，自动执行京东App的各种赚京豆任务，包括：

- 自动检查并启动daka模拟器（与checkin-skill共用）
- 自动检测并安装京东App
- 启动京东应用
- 智能导航到京豆页面
- 执行签到任务
- 执行浏览任务
- 执行游戏任务
- 执行其他赚京豆任务
- 生成任务执行结果报告
- 支持集成到Agent中使用

## 目录结构

```
jdjd/
├── config/           # 配置文件目录
│   └── config.json   # 配置文件
├── scripts/          # 脚本文件目录
│   ├── __init__.py        # 包初始化文件
│   ├── skill_jingdou.py    # 京豆任务主脚本
│   ├── auto_jingdou.py     # 自动任务脚本（供openclaw调用）
│   └── test_jingdou.py     # 测试脚本
├── screenshots/      # 截图保存目录
├── logs/             # 日志文件目录
├── temp/             # 临时文件目录
└── SKILL.md         # Skill说明文档
```

## 环境要求

- Python 3.6 或更高版本
- ADB工具已安装并配置到系统环境变量
- Android模拟器已安装并可正常运行（使用daka模拟器实例）
- 京东App已安装在模拟器中（如未安装，会自动下载并安装）
- Android SDK已安装（用于启动模拟器）

## 使用方法

### 1. 直接运行

```bash
cd jdjd/scripts
python skill_jingdou.py
```

### 2. 测试运行

```bash
cd jdjd/scripts
python test_jingdou.py
```

### 3. 自动任务运行（供openclaw调用）

```bash
cd jdjd/scripts
python auto_jingdou.py
```

### 4. 集成到Agent中

```python
from scripts.skill_jingdou import run_jingdou

# 执行京豆任务
result = run_jingdou()

# 处理任务执行结果
if result['success']:
    print(f"京豆任务执行成功！{result['message']}")
    print(f"任务执行情况: {result['tasks']}")
else:
    print(f"京豆任务执行失败: {result['message']}")
```

### 5. openclaw定时任务配置

在openclaw中配置定时任务，每天自动执行：

```json
{
  "name": "jd-jingdou-daily",
  "schedule": "0 9 * * *",
  "command": "cd /Users/tianyong/skills/jdjd/scripts && python3 auto_jingdou.py",
  "enabled": true
}
```

## 执行流程

1. **检查模拟器状态**：自动检测daka模拟器是否运行，未运行则尝试启动
2. **启动京东应用**：通过ADB命令启动京东App，如未安装则自动下载并安装
3. **导航到京豆页面**：
   - 首页 → 点击我的 tab
   - 我的页面 → 点击京豆入口
4. **执行任务**：
   - 执行签到任务
   - 执行浏览任务
   - 执行游戏任务
   - 执行其他赚京豆任务
5. **汇报结果**：返回任务执行结果

## 配置参数

### 基本配置

| 参数名称 | 描述 | 默认值 |
|---------|------|--------|
| `package_name` | 京东应用包名 | com.jingdong.app.mall |
| `activity_name` | 启动Activity | com.jingdong.app.mall.main.MainActivity |
| `emulator_name` | 模拟器名称 | daka |
| `screenshot_dir` | 截图保存目录 | ../screenshots |
| `download_url` | 京东App下载地址 | https://jdappdown.jd.com/android/jdmall/jdmall.apk |
| `temp_path` | 临时文件保存路径 | ../temp/jingdong.apk |

### 定时任务配置

| 参数名称 | 描述 | 默认值 |
|---------|------|--------|
| `schedule.enabled` | 是否启用定时任务 | true |
| `schedule.daily_time` | 每日执行时间 | 09:00 |
| `schedule.retry_count` | 失败重试次数 | 3 |
| `schedule.retry_interval` | 重试间隔（秒） | 300 |

### 任务配置

| 参数名称 | 描述 | 默认值 |
|---------|------|--------|
| `tasks.signin.enabled` | 是否启用签到任务 | true |
| `tasks.browse.enabled` | 是否启用浏览任务 | true |
| `tasks.browse.max_tasks` | 最大浏览任务数 | 5 |
| `tasks.games.enabled` | 是否启用游戏任务 | true |
| `tasks.other.enabled` | 是否启用其他任务 | true |

## 故障排除

| 问题 | 可能原因 | 解决方案 |
|------|---------|----------|
| ADB连接失败 | ADB未正确安装或模拟器未运行 | 检查ADB安装状态，确保模拟器正常运行 |
| 应用启动失败 | 应用未安装或包名错误 | 确认京东App已安装，检查包名配置 |
| 导航失败 | UI布局不同 | 可能需要调整点击坐标 |
| 模拟器启动失败 | Android SDK未安装或模拟器名称错误 | 检查Android SDK安装状态，确认模拟器名称为daka |
| 下载失败 | 网络连接问题 | 检查网络连接，确保能够访问京东下载服务器 |

## 扩展建议

1. **图像识别**：实现真正的图像识别功能，提高UI元素定位的准确性
2. **坐标适配**：根据不同设备屏幕尺寸自动调整点击坐标，提高兼容性
3. **任务策略**：实现智能任务执行策略，优先执行高收益任务
4. **定时任务**：集成定时执行功能，在最佳时间自动执行任务
5. **多账号支持**：支持多京东账号切换执行任务
6. **结果统计**：添加京豆获取统计功能，记录每日收益

## 注意事项

1. **账号安全**：请确保京东账号已登录并保持登录状态
2. **网络连接**：确保网络连接稳定，避免任务执行过程中网络中断
3. **执行频率**：合理设置任务执行频率，避免过度自动化导致账号风险
4. **模拟器性能**：确保模拟器性能满足需求，避免卡顿影响任务执行
5. **遵守协议**：使用本工具时请严格遵守京东的用户协议和相关法律法规

## 版本信息

- 初始版本：支持基本的京豆任务自动化功能
- 后续版本将持续优化稳定性和扩展性