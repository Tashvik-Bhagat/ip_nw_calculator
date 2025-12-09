"""
Simple CLI entrypoint for Subnet Calculator & Verifier.
"""

import logging

from network_details import calculate_details
from overlap_checker import check_overlaps
from utils import IPNetwork, parse_network_input, parse_networks

LOG = logging.getLogger("subnet_cli")


def configure_logging() -> None:
    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")


def prompt_network(prompt: str) -> IPNetwork:
    # Ask until a valid network is entered.
    while True:
        text = input(prompt).strip()
        try:
            return parse_network_input(text)
        except ValueError as exc:
            print(f"Error: {exc}")
            LOG.debug("Invalid network input '%s': %s", text, exc)


def prompt_multiple_networks() -> list[IPNetwork]:
    # Collect multiple networks until a blank line.
    print(
        "Enter IPv4/IPv6 network or host per line "
        "(e.g., 192.168.1.0/24, 192.168.1.10 255.255.255.0, 2001:db8::/48)."
    )
    print("Blank line to finish.")

    entries: list[str] = []
    while True:
        value = input(f"Network #{len(entries)+1}: ").strip()
        if value == "":
            break
        try:
            parse_network_input(value)
            entries.append(value)
        except ValueError as exc:
            print(f"Error: {exc}")
            LOG.debug("Invalid network entry '%s': %s", value, exc)

    return parse_networks(entries)


def show_network_details(net: IPNetwork) -> None:
    details = calculate_details(net)
    broadcast = details.broadcast_address if details.broadcast_address is not None else "N/A"

    print("\n--- Network Details ---")
    print(f"Input network : {details.network}")
    print(f"Network addr  : {details.network_address}")
    print(f"Broadcast addr: {broadcast}")
    print(f"Usable hosts  : {details.usable_host_count}")
    print(f"Host range    : {details.usable_host_range}\n")


def show_overlaps(nets: list[IPNetwork]) -> None:
    if len(nets) < 2:
        print("Need at least two networks to check overlap.\n")
        return

    overlaps = check_overlaps(nets)
    if not overlaps:
        print("\nNo overlaps detected among the provided networks.\n")
        return

    print("\nOverlaps detected:")
    for idx, span in enumerate(overlaps, start=1):
        print(
            f"{idx}. {span.a} overlaps {span.b} "
            f"span: {span.overlap_start} - {span.overlap_end}"
        )
    print()


def print_menu() -> None:
    print("Subnet Calculator & Verifier")
    print("1) Network details (IPv4/IPv6)")
    print("2) Check overlap (IPv4/IPv6)")
    print("3) Exit")


def run_menu() -> None:
    while True:
        print_menu()
        choice = input("Select an option (1-3): ").strip()
        print()

        if choice == "1":
            net = prompt_network(
                "Enter IPv4/IPv6 address or network "
                "(e.g., 192.168.1.10/24, 192.168.1.0 255.255.255.0, 2001:db8::/48): "
            )
            show_network_details(net)
        elif choice == "2":
            nets = prompt_multiple_networks()
            show_overlaps(nets)
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid selection. Please choose 1, 2, or 3.\n")


def main() -> None:
    configure_logging()
    run_menu()


if __name__ == "__main__":
    main()

