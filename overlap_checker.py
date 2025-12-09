"""
Overlap detection for IPv4 and IPv6 networks.
"""

from typing import Sequence

from utils import IPNetwork, OverlapSpan, detect_overlaps


def check_overlaps(networks: Sequence[IPNetwork]) -> Sequence[OverlapSpan]:
    return detect_overlaps(networks)

