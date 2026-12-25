import argparse

from . import portcheck, subnet


def main(argv=None):
    parser = argparse.ArgumentParser(prog="netkit", description="Small networking helpers")
    sub = parser.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("subnet", help="show details of an IPv4 network")
    s.add_argument("cidr")
    sp = sub.add_parser("split", help="split a network into smaller ones")
    sp.add_argument("cidr")
    sp.add_argument("prefix", type=int)
    p = sub.add_parser("ports", help="check open TCP ports")
    p.add_argument("host")
    p.add_argument("ports", help="for example 22,80,8000-8010")
    args = parser.parse_args(argv)
    try:
        if args.cmd == "subnet":
            for key, value in subnet.info(args.cidr).items():
                print(f"{key:<11} {value}")
        elif args.cmd == "split":
            print("\n".join(subnet.split(args.cidr, args.prefix)))
        else:
            found = portcheck.scan(args.host, portcheck.parse_ports(args.ports))
            print("\n".join(f"{port}/tcp open" for port in found) or "no open ports found")
    except ValueError as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
