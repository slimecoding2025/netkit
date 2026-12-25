import socket
import unittest

from netkit import portcheck, subnet


class SubnetTests(unittest.TestCase):
    def test_slash_24(self):
        result = subnet.info("192.168.1.77/24")
        self.assertEqual(result["network"], "192.168.1.0")
        self.assertEqual(result["broadcast"], "192.168.1.255")
        self.assertEqual(result["hosts"], 254)

    def test_slash_31(self):
        self.assertEqual(subnet.info("10.0.0.0/31")["hosts"], 2)

    def test_split(self):
        self.assertEqual(subnet.split("10.0.0.0/24", 25), ["10.0.0.0/25", "10.0.0.128/25"])


class PortTests(unittest.TestCase):
    def test_parse(self):
        self.assertEqual(portcheck.parse_ports("80,22,8000-8002"), [22, 80, 8000, 8001, 8002])

    def test_parse_rejects_bad_range(self):
        with self.assertRaises(ValueError):
            portcheck.parse_ports("90-10")

    def test_finds_listening_port(self):
        with socket.socket() as server:
            server.bind(("127.0.0.1", 0))
            server.listen()
            port = server.getsockname()[1]
            self.assertEqual(portcheck.scan("127.0.0.1", [port]), [port])


if __name__ == "__main__":
    unittest.main()
