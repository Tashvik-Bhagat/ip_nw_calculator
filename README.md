# IPv4/IPv6 Network Calculator
## Overview
A practical CLI tool for computing network details and detecting overlaps for both IPv4 and IPv6 networks. Designed for networking learners and professionals to validate subnets, understand host ranges, and identify conflicting network allocations.
## Features
- **Interactive CLI menu:** Compute network details (IPv4/IPv6) or check overlaps (IPv4/IPv6).
- **Flexible input support:** Accepts common formats such as `192.168.1.10/24`, `192.168.1.10 255.255.255.0`, `2001:db8::1/64`, `2001:db8::/48`.
- **IPv4 specifics:** Correctly handles `/31` (2 usable hosts per RFC 3021) and `/32` (single host).
- **IPv6 specifics:** Supports `/128` single-host networks and marks broadcast as `N/A` (IPv6 does not use broadcast).
- **Overlap detection:** Accurately identifies overlapping networks and reports the exact overlapping span.
- **Robust validation:** Ensures all inputs are normalized and correctly parsed before processing.
## Usage
1. Navigate to the project directory.
2. Run the CLI tool:
```bash
   python3 run.py
```
3. Follow the interactive menu:
   - 1 — Compute network details
   - 2 — Check overlap between multiple networks
   - 3 — Exit
## Project Structure
- `run.py` — Entry point for the CLI.
- `utils.py` — Shared utilities: parsing, validation, and overlap detection.
- `network_details.py` — Logic for computing network details for IPv4 and IPv6.
- `overlap_checker.py` — Logic for detecting overlaps between networks.
- `README.md` — Project documentation.