# aero-sim Revision Notes

Plain-English study log focused on *why* each topic matters, *what* we achieved, and the mental rules worth remembering.

---

## Week 1 — Day 1: Setting Up a Proper Engineering Workshop

**True Purpose:**
Before writing rocket physics, engineers build a clean, isolated, repeatable workspace. If you scatter scripts on your Desktop using whatever old Python happens to sit on your laptop, updates and package conflicts will eventually break everything.

**What We Did (in plain English):**
- **Built an isolated Python room:** Installed a fast modern setup (`uv` pinned to Python 3.11) on the MacBook Pro M5 instead of relying on outdated system Pythons or heavier tools like Miniconda.
- **Organized the repo like real aerospace software:** Created `aero-sim` with separate spaces for reusable code (`src/`), automated tests (`tests/`), and project rules (`pyproject.toml`).
- **Added safety nets before writing physics:** Set up an automatic code checker (`ruff`) to catch typos/bugs early, and a quick smoke test (`pytest`) proving our math engine starts in high precision (`float64`).
- **Added version-control checkpoints:** Connected the folder to Git and GitHub so every working milestone is saved like a video-game checkpoint and backed up online.

**Key Habits to Remember:**
- Always keep reusable simulation code separate from scratch experiments.
- Use separate Git branches (`feat/...`) for new work so your clean main version (`main`) never breaks.

**Goal Achieved:**
A healthy, professional, ARM64-native aerospace workspace backed up on GitHub—ready for real simulation code.

---

## Week 1 — Day 2: Why Computers Quietly Lie About Numbers

**True Purpose:**
Computers cannot store infinite decimal digits like a textbook does. If an engineer ignores that limit, a simulation can silently freeze in time, lose accuracy, or spit out completely fake speeds **without crashing or showing any error**.

**Big Ideas We Proved (no numbers to memorize):**
- **Single vs. double precision (`float32` vs. `float64`):** `float32` only keeps about 7 reliable digits, while `float64` keeps about 15–17. All physics in `aero-sim` runs in `float64` on the CPU (Apple's GPU mode doesn't natively speed up 64-bit math).
- **Clock freeze:** As a number grows larger (like mission flight time ticking upward), the spacing between consecutive storable numbers gets wider. If your time step becomes smaller than half that spacing, adding it snaps right back to the old time—freezing the clock completely. Our `detect_clock_freeze` check proved this hits `float32` dramatically earlier than `float64`.
- **Machine epsilon (the computer's true limit):** Our `compute_machine_epsilon` loop repeatedly halves a value until the CPU can no longer tell `1 + tiny` apart from `1`, confirming real hardware precision matches NumPy's built-in limits.
- **Smaller steps are NOT always better (the V-shaped error trap):** When estimating speed from two nearby altitude snapshots (`forward_diff_velocity`):
  - **Step too big (Truncation error):** The rocket keeps speeding up during the step, so treating its climb like a straight line misses the curve.
  - **Step too small (Catastrophic cancellation):** Both altitudes are nearly identical, so subtracting them cancels out the real digits and leaves behind tiny rounding dust. Dividing that dust by a microscopic step explodes into wildly wrong speeds—until the clock freezes and speed drops to zero.
  - **The sweet spot:** Every precision level has an ideal middle-ground step size. `float64` goes vastly deeper and more accurate before noise takes over, whereas `float32` hits garbage almost immediately.
- **Soft landing to zero (Subnormal underflow):** When numbers shrink past the smallest normal value, IEEE 754 does not slam straight to zero—it fades out gradually, trading accuracy bits to stay nonzero a bit longer before finally rounding to zero.

**Coding & Engineering Lessons Learned:**
- First real Python building blocks: `import`, docstrings (`"""..."""`), `def` functions with type hints, indentation instead of `{ }`, `while`/`for` loops, `f""` printing, and splitting long lines cleanly.
- **Always check units:** Writing `accel + t` instead of `accel * t` looked harmless to Python, ran without crashing, and silently broke every error calculation until we audited the physics.
- **Save before running tools:** VS Code linters and Git only read what is saved to disk (`Cmd + S`), not unsaved editor tabs.

**Goal Achieved:**
Built and verified your first reusable aerospace diagnostics module (`src/aero_sim/numerics.py`), ran a side-by-side precision lab (`day2_sweep.py`), locked in your first working Git checkpoint, and earned an instinct you will use for every future solver: **stay in `float64`, check your units, and never assume shrinking a step always improves accuracy.**



## Week 1 — Day 3: International Standard Atmosphere (ISA, 0–20 km)

**True Purpose**
A rocket flies through air that gets thinner, colder, and lighter as it climbs. Before we can calculate air resistance (drag) or flight motion later, we need a reliable model that tells us the air's temperature, pressure, density, and speed of sound at any height from the ground up to 20 km.

**What We Built / Learned**
- Built `src/aero_sim/atmosphere.py` with `isa_atmosphere(altitude_m)` in standard SI units, paired with automatic checks in `tests/test_atmosphere.py`.
- **Two layers split at 11 km:**
  - From 0 to 11 km, air cools steadily (from 15 °C on the ground to -56.5 °C at 11 km) and pressure shrinks along a power curve (dropping to about half of ground pressure by 5 km).
  - From 11 to 20 km, temperature stays flat while pressure shrinks smoothly along an exponential curve.
- **Density and speed of sound:** Density keeps falling the whole way up because less air weighs down from above. Speed of sound tracks temperature (warm particles pass a push faster), so it slows down up to 11 km and then stays flat.
- **Hot vs. cool air at the same pressure:** Hot air particles move faster and hit harder, so fewer of them are needed to make the same push. That means hot air is lighter (lower density) even though sound moves faster through it.
- **Where the model stops being true:** It assumes dry, calm, average weather and steady gravity (using height adjusted for gravity). It ends at 20 km because higher up, the ozone layer starts warming the air again.

**Key Lessons / Mistakes Caught**
- **Do not apply the 11 km pressure drop twice:** Multiplying the already-dropped 11 km pressure by a rounded ratio created a sudden cliff at 11 km. Computing the 11 km hand-off directly from the lower layer's formula made the join completely smooth.
- **Keep constants at the top and shared math once:** Fixed physics numbers belong once at the top in `ALL_CAPS`, and density and speed of sound belong once underneath the `if / elif / else` block.
- **Save before running (`Cmd + S`):** A white dot on a VS Code tab means the terminal is still running an older copy on disk.
- **New Python and testing tools:** `import math` (`sqrt`, `exp`), `**` for powers, `raise ValueError` to stop bad heights right away, `_` to skip outputs you do not need, and `pytest` (`assert`, `pytest.approx`, and `pytest.raises`) to check everything automatically.

**Goal Achieved**
I now have a tested, smooth 0–20 km standard atmosphere model that rejects out-of-range heights and passes all automated checks. It will become the sky our sounding rocket simulator flies through next.