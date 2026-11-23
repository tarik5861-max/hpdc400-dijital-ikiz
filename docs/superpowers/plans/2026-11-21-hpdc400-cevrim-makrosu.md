# HPDC-400 Çevrim Animasyonu Planı

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Create `HPDC400_cevrim.FCMacro` to simulate a complete high-pressure die casting cycle (closing, locking, injection, cooling, opening, ejector stroke, core pull, and lubrication) in FreeCAD with smooth timing and visual status updates.

**Architecture:** Build upon `HPDC400_hareket.FCMacro` and `lib/kinematics.py`, adding an extended state machine (`mengene`, `enjeksiyon`, `itici`, `maca`, `yaglama`) and a dedicated FreeCAD macro script that automates the full cycle phases sequentially.

**Tech Stack:** FreeCAD Python API (`FreeCAD`, `FreeCADGui`, `PySide.QtCore`), JSON parameter files (`params/params.json`), kinematics engine (`lib/kinematics.py`).

**Spec:** `docs/YOL_HARITASI.md` (Kademe 1b çevrim animasyonu makrosu)

## Global Constraints
- Single source of truth: `params/params.json` and `params/bom.json`. No hardcoded geometric values in scripts.
- Compatible with FreeCAD 0.21+ / Python 3.x.
- All checks (`python checks/check.py`) must remain GREEN (0 errors, 0 warnings).

## Review Focus
- **Timing and Phase Synchronization:** Ensuring state transitions between closing, injection, cooling, opening, and ejection do not jump abruptly.
- **Hose and Flexible Line Update:** Hoses must correctly re-route or track moving platens dynamically during the cycle via `lib/hortum_pose.py`.
- **UI Responsiveness:** Using `QtCore.QTimer` properly so FreeCAD UI remains responsive and can be stopped at any time via `hpdc_durdur()`.
- **Exception Safety:** Gracefully handle missing objects or unexpected macro calls when the document is not loaded.
- **State Reset:** Ensure stopping or resetting the cycle returns the machine to the nominal locked reference position (s=0).

---

## Task 1: Create `HPDC400_cevrim.FCMacro` Script Structure & Cycle States

**Files:**
- Create: `HPDC400_cevrim.FCMacro`
- Test: Manual execution via FreeCAD MCP / macro runner.

**Interfaces:**
- Consumes: `lib/kinematics.py`, `lib/hortum_pose.py`, `params/params.json`
- Produces: `hpdc_cevrim_baslat()`, `hpdc_cevrim_durdur()`, `hpdc_cevrim_poz(faz, u)`

- [ ] **Step 1: Write `HPDC400_cevrim.FCMacro` skeleton with phase definitions**

```python
# HPDC-400 - Tam Dokum Cevrimi Animasyonu (Kademe 1b)
# Adimlar: Kapa -> Kilitle -> Yavas/Hizli Vurus -> Bekle -> Ac -> Itici Ileri/Geri -> Bitis
import os, sys, json, math, importlib
import FreeCAD as App, FreeCADGui as Gui
from PySide import QtCore

_ROOT = os.environ.get("HPDC_ROOT") or r"C:\Users\pc\Desktop\hpdc400"
if os.path.join(_ROOT, "lib") not in sys.path:
    sys.path.insert(0, os.path.join(_ROOT, "lib"))
import kinematics, hortum_pose
importlib.reload(kinematics)
importlib.reload(hortum_pose)
import Part

_P = json.load(open(os.path.join(_ROOT, "params", "params.json"), encoding="utf-8"))
_G = _P["global"]
_doc = App.getDocument("HPDC400")
```

- [ ] **Step 2: Implement full cycle timeline state machine (`_tick_cevrim`)**

Define the timing intervals for each phase in a standard 10-second casting cycle:
1. `0.0s - 2.0s`: Kalıp kapama (`s` from 1.0 down to 0.0)
2. `2.0s - 2.5s`: Kilitleme / Sıkıştırma (`s = 0.0`)
3. `2.5s - 3.5s`: Enjeksiyon vuruşu (yavaş + hızlı - plunger hareketi, simüle edilmiş plaka/itici pozisyonları)
4. `3.5s - 5.5s`: Soğuma / Bekleme (`s = 0.0`)
5. `5.5s - 7.5s`: Kalıp açma (`s` from 0.0 up to 1.0)
6. `7.5s - 9.0s`: İtici ileri / geri (parça çıkarma)
7. `9.0s - 10.0s`: Boşta / Hazırlık

- [ ] **Step 3: Add status bar reporting and controls (`hpdc_cevrim_baslat`, `hpdc_cevrim_durdur`)**

- [ ] **Step 4: Verify syntax and basic execution capability**

Run python syntax check: `python -m py_compile HPDC400_cevrim.FCMacro`
Expected: Success (0 errors)

- [ ] **Step 5: Commit**

```bash
git add HPDC400_cevrim.FCMacro docs/superpowers/plans/2026-11-21-hpdc400-cevrim-makrosu.md
git commit -m "feat: add HPDC400_cevrim.FCMacro full casting cycle simulation plan and skeleton"
```
