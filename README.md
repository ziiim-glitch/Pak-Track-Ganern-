# Pak! Track, Ganern!

Pak! Track, Ganern! is a Python-based Operating Systems disk scheduling simulator and interactive visualizer. It computes head seek sequences and renders a real-time animated hard disk drive (HDD) actuator arm across **FCFS**, **SSTF**, and **SCAN** algorithms.

## Key Features
- **First-Come, First-Served:** Services requests strictly in arrival order without sorting or skipping, preserving duplicates.
- **Shortest Seek Time First:** Selects the pending request closest to the current head position, breaking distance ties by choosing the lowest cylinder number.
- **SCAN / Elevator:** Sweeps in a chosen initial direction, hitting the disk boundary before reversing direction.
- **Input Validation:** Guards against non-integer values, invalid cylinder ranges, and out-of-bounds requests.
- **Animated Platter & Actuator Visual:** Renders a custom metallic-themed HUD alongside a composite HDD platter and rotating actuator arm, smoothly interpolating arm rotation angles between outer and inner cylinders while highlighting the active step in the results table.

## Tech Stack
- **Language:** Python 3[cite: 1, 2, 3, 4, 5]
- **GUI & Graphics:** Tkinter and Pillow
