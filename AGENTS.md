# PROJECT KNOWLEDGE BASE

**Generated:** 2026-04-10
**Type:** Python Android Automation (JD.com Jingdou)

## OVERVIEW
Android automation tool for JD.com (京东) app - automates earning "京豆" (beans) rewards via sign-in, browsing, and games. Uses ADB to control Android emulator.

## STRUCTURE
```
jdjd/
├── config/          # JSON configs (main, coordinates, tasks)
├── doc/             # Documentation (doubao.md, traesolo.md)
├── logs/            # Runtime logs
├── screenshots/     # UI screenshots (58 files)
├── scripts/         # Skill scripts + test files (20 files)
├── src/
│   ├── core/        # 6 modules (adb, config, coordinate, navigation, service, task, ui)
│   ├── tests/       # Unit tests (unittest)
│   └── utils/       # Logger + helpers
├── temp/            # Temp files
├── get_bean_count.py    # Utility script
└── SKILL.md            # Skill documentation
```

## WHERE TO LOOK
| Task | Location | Notes |
|------|----------|-------|
| Main entry | `src/main.py` | Run via `python src/main.py` |
| Core logic | `src/core/service.py` | JingdouService orchestrator |
| ADB control | `src/core/adb.py` | Device/emulator control |
| Config | `config/config.json` | App settings, coordinates, tasks |
| Run automation | `scripts/skill_jingdou.py` | Main skill entry |

## CONVENTIONS
- **Config**: JSON files in `/config`, dot-notation access (`config.get('key.subkey')`)
- **Logging**: Custom Logger in `src/utils/logger.py`, levels: debug/info/warning/error
- **Type hints**: Python 3.6+ compatible (Optional, Dict, List)
- **Testing**: unittest (not pytest), `test_*.py` files in `src/tests/`
- **No CI/CD**: No GitHub Actions, Makefile, or Docker
- **Chinese docstrings**: Code uses Chinese comments/docs

## ANTI-PATTERNS (THIS PROJECT)
- **No packaging**: No setup.py/pyproject.toml - runs as loose script collection
- **No linter config**: No .eslintrc, pyproject.toml, or requirements.txt
- **Hardcoded fallback**: `get_bean_count()` has hardcoded return 94 as fallback
- **No type checking**: No mypy/pyright configured

## UNIQUE STYLES
- Fallback coordinate chains for reliability (e.g., home_button: 3 fallback positions)
- Swipe patterns for scratch card interaction (3-round gestures)
- Task retry system (3 retries, 300s interval)
- 18 configurable tasks with priorities

## COMMANDS
```bash
# Run main automation
cd /Users/tianyong/skills/jdjd && python src/main.py

# Run skill directly
python scripts/skill_jingdou.py

# Run auto task (openclaw integration)
python scripts/auto_jingdou.py

# Run tests
python -m unittest discover -s src/tests
```

## NOTES
- Uses Android emulator (configurable name in `config.json` → `emulator_name: pingan`)
- Requires ADB in PATH or configured paths in `config.json`
- Screenshot disabled by default, debug=true
- Log level: debug