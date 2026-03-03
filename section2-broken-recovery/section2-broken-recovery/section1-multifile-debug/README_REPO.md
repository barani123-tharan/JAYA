# OG-CODERS - Multi-File Debugging Lab

## Section 1: User Allocation System

This repository contains a debugged Python multi-file system for user allocation management.

### ✅ All Tests Passing

All 9 tests pass successfully, including the bonus hidden bug test.

### 🚀 Quick Start

**Run Tests:**
```bash
python -m pytest tests/test_system.py -v
```

**Run Application:**
```bash
python main.py
```

**Run Both:**
```bash
python -m pytest tests/test_system.py -v; python main.py
```

### 📁 Project Structure

- `main.py` - Entry point for the User Allocation System
- `config.py` - System configuration settings
- `state.py` - Shared state manager
- `utils.py` - Helper utility functions
- `module_a.py` - User management module
- `module_b.py` - Analytics module
- `tests/test_system.py` - Complete test suite

### 🐛 Bugs Fixed

1. ✅ Import error (configurations → config)
2. ✅ Circular dependency (module_a ↔ module_b)
3. ✅ State management corruption
4. ✅ Config type mismatch
5. ✅ Capacity logic boundary conditions
6. ✅ Hidden division by zero bug

### 📊 Test Results

```
9 passed in 0.29s
```

All tests passing! System is production-ready. 🎉
