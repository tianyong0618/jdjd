# SCRIPTS KNOWLEDGE BASE

**Generated:** 2026-04-10
**Type:** Entry Point Scripts for JD.com Automation

## OVERVIEW
Executable scripts serving as entry points for running automation tasks. Each script targets a specific workflow (skill execution, testing, quick verification).

## WHERE TO LOOK
| Script | Purpose | When to Use |
|--------|---------|-------------|
| `skill_jingdou.py` | Main skill runner (205KB) | Full automation run |
| `auto_jingdou.py` | OpenCLAW integration | Scheduled/auto execution |
| `test_jingdou.py` | Core test runner | Debug automation flow |
| `test_simple.py` | Simplified test | Quick sanity check |
| `test_signin_*.py` | Sign-in testing | Test sign-in only |
| `quick_verify.py` | Quick verification | Fast smoke test |
| `final_*.py` | End-to-end validation | Full run verification |

## SCRIPT CATEGORIES
- **Skill scripts**: `skill_jingdou.py` - orchestrates full Jingdou workflow
- **Auto scripts**: `auto_jingdou.py` - integrates with external schedulers
- **Test scripts**: `test_*.py` - isolated component testing
- **Quick scripts**: `quick_*.py` - fast smoke tests
- **Final scripts**: `final_*.py` - comprehensive validation

## RUNNING SCRIPTS
```bash
# Full automation (skill entry)
python scripts/skill_jingdou.py

# OpenCLAW auto task
python scripts/auto_jingdou.py

# Run specific test
python scripts/test_simple.py

# Quick verification
python scripts/quick_verify.py

# Final validation
python scripts/final_test_precise.py
```

## NOTES
- All scripts import from `src/` core modules
- No subdirectories; flat file structure
- `__init__.py` marks this as a Python package