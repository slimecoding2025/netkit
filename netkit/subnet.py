"""IPv4 subnet calculations built on the standard library."""
import ipaddress


def info(cidr):
    net = ipaddress.ip_network(cidr, strict=False)
    if net.version != 4:
        raise ValueError("only IPv4 is supported")
    # /31 and /32 have no separate network or broadcast address
    if net.prefixlen >= 31:
        first, last, hosts = net[0], net[-1], net.num_addresses
    else:
        first, last, hosts = net[1], net[-2], net.num_addresses - 2
    return {
        "network": str(net.network_address),
        "netmask": str(net.netmask),
        "broadcast": str(net.broadcast_address),
        "first_host": str(first),
        "last_host": str(last),
        "hosts": hosts,
    }


def split(cidr, new_prefix):
    net = ipaddress.ip_network(cidr, strict=False)
    return [str(n) for n in net.subnets(new_prefix=new_prefix)]
