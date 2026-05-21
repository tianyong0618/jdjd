# CORE MODULES

**Generated:** 2026-04-10

## OVERVIEW
Core automation engine - 7 modules handling ADB, config, coordinates, navigation, UI parsing, and task execution.

## STRUCTURE
```
src/core/
├── adb.py           # AdbController - device/emulator control via ADB
├── config.py        # ConfigManager - JSON config handler with dot-notation
├── coordinate.py    # CoordinateManager - touch input with fallback chains
├── navigation.py    # NavigationService - UI state transitions
├── service.py       # JingdouService - main orchestrator
├── task.py          # TaskExecutor - 18 configurable tasks with retry
└── ui.py            # UiParser - UI XML parsing from dumpsys
```

## WHERE TO LOOK
| Need | Module | Key Functions |
|------|--------|---------------|
| Tap/click | `coordinate.py` | `tap()`, `tap_with_fallback()` |
| Execute task | `task.py` | `execute()`, `retry()` |
| Parse UI | `ui.py` | `parse_xml()`, `find_element()` |
| Navigate | `navigation.py` | `navigate_to()`, `back()` |
| ADB control | `adb.py` | `shell()`, `input_tap()`, `screenshot()` |
| Load config | `config.py` | `get()`, `load()` |
| Orchestrate | `service.py` | `run_all()`, `run_single()` |

## UNIQUE STYLES
- **Module loggers**: Each core module writes to own log file (`logs/adb.log`, `logs/service.log`, etc.)
- **Fallback chains**: 3 fallback positions per target (primary/fail1/fail2)
- **Task retry**: 3 retries with 300s interval between attempts
- **UI snapshot**: Dumps XML via `uiautomator dump` for element detection

## CONVENTIONS
- All modules import custom Logger from `src/utils/logger.py`
- Each module has dedicated logger (e.g., `Logger('adb')`, `Logger('service')`)
- No cross-module log mixing - isolated log files per module