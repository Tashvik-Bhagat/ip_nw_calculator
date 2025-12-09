"""
Utility functions for parsing and validating IPv4/IPv6 networks.
"""

import ipaddress
from dataclasses import dataclass
from typing import Iterable, List, Optional, Sequence, Union

# Simple aliases for clarity
IPNetwork = Union[ipaddress.IPv4Network, ipaddress.IPv6Network]
IPAddress = Union[ipaddress.IPv4Address, ipaddress.IPv6Address]


def mask_to_prefix(mask: str) -> Optional[int]:
    """
    Turn a subnet mask string into a prefix length.
    Accepts: "/24", "24", "255.255.255.0", "/64", "64".
    Returns None when the mask is invalid.
    """
    if mask is None:
        return None

    text = mask.strip()
    if not text:
        return None

    if text.startswith("/"):
        text = text[1:]

    # Try numeric prefix first (covers IPv4 and IPv6)
    try:
        prefix = int(text)
        if 0 <= prefix <= 128:
            return prefix
    except ValueError:
        pass

    # Try dotted IPv4 mask
    try:
        net = ipaddress.ip_network(f"0.0.0.0/{text}", strict=False)
        return net.prefixlen
    except ValueError:
        return None


def parse_network_input(value: str) -> IPNetwork:
    """
    Parse input like:
    - "192.168.1.0/24"
    - "192.168.1.10 255.255.255.0"
    - "192.168.1.10 /24"
    - "2001:db8::1/64"
    - "2001:db8::/48"
    """
    if value is None:
        raise ValueError("Empty network input.")

    value = value.strip()
    if not value:
        raise ValueError("Empty network input.")

    parts = value.split()
    if len(parts) == 2:
        ip_part, mask_part = parts
        prefix = mask_to_prefix(mask_part)
        if prefix is None:
            raise ValueError(f"Invalid mask: '{mask_part}'")
        cidr = f"{ip_part}/{prefix}"
    elif len(parts) == 1:
        if "/" in parts[0]:
            cidr = parts[0]
        else:
            raise ValueError("Missing mask. Use CIDR or 'IP mask' format.")
    else:
        raise ValueError("Too many parts. Use CIDR or 'IP mask' format.")

    try:
        net = ipaddress.ip_network(cidr, strict=False)
    except ValueError as exc:
        raise ValueError(f"Invalid network '{cidr}': {exc}") from exc

    if not isinstance(net, (ipaddress.IPv4Network, ipaddress.IPv6Network)):
        raise ValueError("Only IPv4/IPv6 networks are supported.")
    return net


def parse_networks(values: Iterable[str]) -> List[IPNetwork]:
    """
    Parse several network strings at once.
    """
    nets: List[IPNetwork] = []
    for v in values:
        nets.append(parse_network_input(v))
    return nets


@dataclass
class OverlapSpan:
    """
    Simple container for overlap info.
    """

    a: IPNetwork
    b: IPNetwork
    overlap_start: IPAddress
    overlap_end: IPAddress


def detect_overlaps(networks: Sequence[IPNetwork]) -> List[OverlapSpan]:
    """
    Find overlaps between networks (IPv4 only overlaps IPv4, IPv6 only IPv6).
    """
    overlaps: List[OverlapSpan] = []
    for i, net_a in enumerate(networks):
        for net_b in networks[i + 1 :]:
            if net_a.version != net_b.version:
                continue
            if not net_a.overlaps(net_b):
                continue
            start = max(net_a.network_address, net_b.network_address)
            end = min(net_a.broadcast_address, net_b.broadcast_address)
            overlaps.append(OverlapSpan(net_a, net_b, start, end))
    return overlaps

