"""Check which TCP ports accept a connection. Use only on hosts you may test."""
import socket
from concurrent.futures import ThreadPoolExecutor


def is_open(host, port, timeout=1.0):
    try:
        with socket.create_connection((host, port), timeout=timeout):
            return True
    except OSError:
        return False


def parse_ports(text):
    """Turn '22,80,8000-8003' into a sorted list of port numbers."""
    ports = set()
    for part in text.split(","):
        start, _, end = part.strip().partition("-")
        low, high = int(start), int(end or start)
        if not 1 <= low <= high <= 65535:
            raise ValueError("invalid port range: " + part)
        ports.update(range(low, high + 1))
    return sorted(ports)


def scan(host, ports, timeout=1.0):
    with ThreadPoolExecutor(max_workers=32) as pool:
        results = pool.map(lambda p: (p, is_open(host, p, timeout)), ports)
        return [port for port, up in results if up]
