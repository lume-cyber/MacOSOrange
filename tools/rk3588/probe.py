#!/usr/bin/env python3
"""Read-only Linux device-tree inventory for original Orange Pi 5 bring-up."""
import argparse
import json
from pathlib import Path


DEFAULT_ROOT = Path('/sys/firmware/devicetree/base')


def strings(node, name):
    try:
        return [part.decode('ascii') for part in (node / name).read_bytes().split(b'\0') if part]
    except (FileNotFoundError, UnicodeDecodeError):
        return []


def report(root):
    compatible = strings(root, 'compatible')
    if not {'xunlong,orangepi-5', 'rockchip,rk3588s'} <= set(compatible):
        raise ValueError('Expected the original Orange Pi 5 (RK3588S) device tree')
    cpus = []
    for node in sorted((root / 'cpus').glob('cpu@*')):
        if strings(node, 'device_type') == ['cpu']:
            cpus.append({'node': node.name, 'compatible': strings(node, 'compatible'),
                         'status': strings(node, 'status') or ['okay (implicit)']})
    # Only allowlisted DT properties; no serial-number, MAC, bootargs or disk contents.
    aliases = root / 'aliases'
    uart = {node.name: strings(aliases, node.name)
            for node in sorted(aliases.glob('serial*')) if node.name[6:].isdigit()}
    psci = strings(root / 'psci', 'method')
    timer = strings(root / 'timer', 'compatible')
    return {'schema': 1, 'model': strings(root, 'model'), 'compatible': compatible,
            'cpu_nodes': cpus, 'psci_method': psci, 'timer_compatible': timer,
            'uart_aliases': uart, 'stdout_path': strings(root / 'chosen', 'stdout-path')}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--dt-root', type=Path, default=DEFAULT_ROOT,
                        help='Live device-tree directory or local test fixture')
    args = parser.parse_args()
    try:
        print(json.dumps(report(args.dt_root), indent=2, sort_keys=True))
    except (OSError, ValueError) as exc:
        parser.exit(1, f'probe: {exc}\n')


if __name__ == '__main__':
    main()
