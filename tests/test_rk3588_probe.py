import importlib.util
import tempfile
import unittest
from pathlib import Path


SPEC = importlib.util.spec_from_file_location(
    'probe', Path(__file__).resolve().parents[1] / 'tools/rk3588/probe.py')
probe = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(probe)


class ProbeTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)

    def put(self, path, data):
        f = self.root / path
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_bytes(data)

    def board(self):
        self.put('compatible', b'xunlong,orangepi-5\0rockchip,rk3588s\0')
        self.put('model', b'Xunlong Orange Pi 5\0')

    def test_inventory_and_privacy(self):
        self.board()
        self.put('cpus/cpu@0/device_type', b'cpu\0')
        self.put('cpus/cpu@0/compatible', b'arm,cortex-a55\0')
        self.put('psci/method', b'smc\0')
        self.put('aliases/serial2', b'/serial@feb50000\0')
        self.put('chosen/stdout-path', b'serial2:1500000n8\0')
        self.put('serial-number', b'private-serial\0')
        self.put('chosen/bootargs', b'private-bootargs\0')
        result = probe.report(self.root)
        self.assertEqual(result['cpu_nodes'][0]['compatible'], ['arm,cortex-a55'])
        self.assertEqual(result['psci_method'], ['smc'])
        self.assertEqual(result['uart_aliases'], {'serial2': ['/serial@feb50000']})
        self.assertNotIn('private-', str(result))

    def test_other_board_rejected(self):
        self.put('compatible', b'xunlong,orangepi-5-plus\0rockchip,rk3588\0')
        with self.assertRaises(ValueError):
            probe.report(self.root)

    def test_missing_optional_properties(self):
        self.board()
        result = probe.report(self.root)
        self.assertEqual(result['cpu_nodes'], [])
        self.assertEqual(result['uart_aliases'], {})
        self.assertEqual(result['timer_compatible'], [])


if __name__ == '__main__':
    unittest.main()
