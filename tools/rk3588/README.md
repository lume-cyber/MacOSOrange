# RK3588S hardware inventory

M0 diagnostic only. This is not a bootloader or macOS installer.

## On the original Orange Pi 5

Boot a known-good Linux distribution on the board. From this branch's repository root:

```sh
python3 tools/rk3588/probe.py
```

No sudo is required on normal Linux installations where the live device tree is readable. The probe rejects other board identities. It reports allowlisted device-tree fields for model, CPU nodes, PSCI, timer compatibility and UART aliases; it excludes boot arguments, serial number, MAC addresses and storage contents. Review output before sharing. Empty optional values mean the node/property was not present or could not be decoded; they are not proof a subsystem is absent.

Record the Linux distribution and kernel release, exact board variant, RAM capacity and known boot firmware version separately. Confirm the actual UART connector, voltage and baud rate against the board manual before attaching an adapter.

## Host-side regression checks

```sh
python3 -B -m unittest discover -s tests -p test_rk3588_probe.py -v
```

The tests use synthetic device-tree fixtures and do not validate real hardware. The original Raspberry Pi build configuration remains unchanged.

No flashing or boot image creation is part of this step. Continue to M1 only once the real hardware report and boot documentation are available.
