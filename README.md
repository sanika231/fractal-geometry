# Fractal Geometry

## Overview
<br>This repository contains recursive fractal simulations using Python to explore effects of parameter variations on geometric scaling of fractals.<br>

## Parameter Exploration & Visual Outputs
Across each model, I systematically modified variables such as branching angle (θ), geometric scaling ratio, and recursion level to observe self-similarity and boundary behavior.

| Fractal Model | Source | Parameters Varied | Mathematical Observation | Visual Comparison |
| :--- | :--- | :--- | :--- | :--- |
| **1. Binary Fractal Tree** | Reference Implementation | Angle (θ), Scaling, Number of Levels | Increasing number of levels drawn produces canopy overlap; terminal nodes scale exponentially as 2ⁿ. | ![Fractal Tree](outputs/fractal_tree.png) |
| **2. Fractal 2** | Reference Implementation | Recursion levels, Side length | Increasing number of recursive levels subdivides each segment, increasing the perimeter while maintaining bounded area. | ![Fractal 2](outputs/fractal2.png) |
| **3. Rhombus Snowflake** | **Original Design** | Turn angle, Scaling factor | A multicolored, symmetric snowflake is drawn using angles of 70° and 110°, where each branch has three sub-branches ranging in 45° angles. | ![Custom Fractal - Rhombus Snowflake](outputs/custom_rhombus.png) |
| **4. Koch Shaped Snowflake** | **Original Design** | Turn angle, Scaling factor | Symmetric edges draw using angles of 70° and 140°, with circular markers drawn at tips, and scaled to 0.4 size. | ![Custom Fractal - Koch Shaped Snowflake](outputs/custom_koch.png) |

## Original Fractal Design: Rhombus Snowflake
* **Base Shape & Symmetry:** Built around a diamond shape with internal angles of 70° and 110°, accented with circular vertex markers at tips.
* **Recursive Step:** At each level of recursion, every outer rhombus corner receives three recursive sub-rhombuses, creating an interlocking, multi-branching snowflake structure.
* **Base Case:** Recursion terminates when `levels == 0`, at which point nothing else is drawn.
* **Visual Behavior:** The fractal shrinks segment lengths at subsequent levels, causing the sub-rhombuses to translate outward and overlap into a symmetrical lattice structure.
* **Key Findings:** Increasing the recursive levels tripled the number of outer rhombuses (3ⁿ expansion). Changing the branch angles (0,45,-45) or scaling offset (1.6) controlled whether adjacent branches remained distinct or experienced overlap. 

## Original Fractal Design: Koch Shaped Snowflake
* **Base Shape & Symmetry:** Built around a hexagon shape, where each side is replaced at each subsequent recursive level, forming a six sided snowflake shape.
* **Recursive Step:** At each level of recursion, every straight segment of the rhombus is replaced by four scaled sub-segments, oriented with angles of 70° and 140° to achieve a Koch adjacent triangle spike.
* **Base Case:** Recursion terminates when `levels == 0`, at which point the turtle draws a hexagon shape with no spikes.
* **Visual Behavior:** Across recursive calls, each subsequent length is scaled by a factor of `0.4`, causing each sub level to shrink as a result.
* **Key Findings:** Increasing recursive levels changes each straight edge to a smaller four spiked pattern. Adjusting the scale factor (0.4) or shape angles changes the sharpness of the peaks drawn and size of the shape.

## How to Run
All scripts use Python's built-in `turtle` library and require no external installations.

1. Download or clone this repository to your computer.
2. Open **Python IDLE** (included with standard Python 3 installations).
3. Go to **File > Open** and select any script inside the `src/` folder (e.g., `src/fractal_tree.py`).
4. Select **Run > Run Module** from the top menu to launch the graphics window.

## Acknowledgments
* The foundational algorithms for the Binary Fractal Tree and Fractal #2 were adapted from introductory Python `turtle` tutorials by Tech With Tim, then modified to support systematic parameter testing.
