Subnet Calculator & Verifier
============================

Features
--------
- Interactive menu: network details (IPv4/IPv6) and overlap checking (IPv4/IPv6).
- Input normalization for common forms: `192.168.1.10/24`, `192.168.1.10 255.255.255.0`, `2001:db8::1/64`, `2001:db8::/48`.
- IPv4 handling honors /31 (two usable hosts per RFC 3021) and /32 (single host); IPv6 includes /128 single-host handling and marks broadcast as N/A.
- Overlap reporting lists each overlapping pair with the exact overlapping span.
- Logging enabled by default at INFO (adjust in `configure_logging` if needed).

Usage
-----
- Interactive menu:
  - `python3 run.py`
  - Options: 1) Network details, 2) Check overlap, 3) Exit

Project Structure
-----------------
- `run.py` — CLI entrypoint.
- `utils.py` — parsing, mask/prefix helpers, overlap span detection.
- `network_details.py` — feature 1 logic.
- `overlap_checker.py` — feature 2 logic.

