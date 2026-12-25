# netkit

A small command line tool for everyday networking tasks, written in Python with the standard library only.

```bash
python -m netkit.cli subnet 192.168.1.77/24
python -m netkit.cli split 10.0.0.0/24 26
python -m netkit.cli ports 127.0.0.1 22,80,8000-8010
```

## Tests

```bash
python -m unittest -v
```

Only check ports on machines you own or are allowed to test.
