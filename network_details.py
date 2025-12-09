"""
Compute network details for IPv4 and IPv6.
"""

import ipaddress
from dataclasses import dataclass
from typing import Optional

from utils import IPAddress, IPNetwork


@dataclass
class NetworkDetails:
    network: IPNetwork
    network_address: IPAddress
    broadcast_address: Optional[IPAddress]
    usable_host_range: str
    usable_host_count: int


def _ipv4_details(net: ipaddress.IPv4Network) -> NetworkDetails:
    prefix = net.prefixlen

    if prefix == 32:
        broadcast = None
        usable_count = 1
        host_range = str(net.network_address)
    elif prefix == 31:
        broadcast = None  # RFC 3021
        first = net.network_address
        last = net.broadcast_address
        usable_count = 2
        host_range = f"{first} - {last}"
    else:
        broadcast = net.broadcast_address
        usable_count = max(net.num_addresses - 2, 0)
        if usable_count > 0:
            first = net.network_address + 1
            last = net.broadcast_address - 1
            host_range = f"{first} - {last}"
        else:
            host_range = "No usable hosts"

    return NetworkDetails(
        network=net,
        network_address=net.network_address,
        broadcast_address=broadcast,
        usable_host_range=host_range,
        usable_host_count=usable_count,
    )


def _ipv6_details(net: ipaddress.IPv6Network) -> NetworkDetails:
    # IPv6 has no broadcast; use the last address as the end of range.
    if net.prefixlen == 128:
        broadcast = None
        usable_count = 1
        host_range = str(net.network_address)
    else:
        broadcast = None
        usable_count = net.num_addresses
        first = net.network_address
        last = net[-1]
        host_range = f"{first} - {last}"

    return NetworkDetails(
        network=net,
        network_address=net.network_address,
        broadcast_address=broadcast,
        usable_host_range=host_range,
        usable_host_count=usable_count,
    )


def calculate_details(net: IPNetwork) -> NetworkDetails:
    if isinstance(net, ipaddress.IPv4Network):
        return _ipv4_details(net)
    if isinstance(net, ipaddress.IPv6Network):
        return _ipv6_details(net)
    raise TypeError("Unsupported network type")

