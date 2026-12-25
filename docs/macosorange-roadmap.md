# MacOSOrange — RK3588S bring-up

Status: **research only; Orange Pi 5 cannot boot this fork yet.** No installation image is offered.

## Scope and acceptance gates

Reference board: original Orange Pi 5 (RK3588S), not the 5B, Plus, Max or Ultra. RAM size and firmware version must be recorded for each hardware test. Keep Pectin's Raspberry Pi build working and isolate Rockchip-specific code.

| Gate | Deliverable | Evidence required |
| --- | --- | --- |
| M0 | Hardware inventory and repeatable lab setup | Read-only hardware report from real board, confirmed DT and UART settings |
| M1 | Independent ARM64 boot diagnostic | UART output on real hardware; exception level, timer and memory verified |
| M2 | Kernel handoff research | Reproducible early startup diagnostics with exact OS build and firmware versions |
| M3 | Storage and userspace | Correct DMA, interrupt routing, storage discovery and startup logs |
| M4 | Basic display and input | Repeatable framebuffer and desktop test |
| M5 | GPU and multimedia | Mali-specific backend validated by conformance and workload tests |

Do not claim a gate is complete before hardware evidence is recorded.

## First engineering task

Collect a sanitized Linux device-tree inventory on the Orange Pi before modifying the boot shim. Use the development branch's `tools/rk3588/probe.py` when available. It is read-only; it does not write SPI flash, firmware, disks or persistent settings. Record firmware version separately without serial numbers or account information.

Compare the live device tree with Linux's [Orange Pi 5 DTS](https://github.com/torvalds/linux/blob/master/arch/arm64/boot/dts/rockchip/rk3588s-orangepi-5.dts) and [RK3588 base DTSI](https://github.com/torvalds/linux/blob/master/arch/arm64/boot/dts/rockchip/rk3588-base.dtsi). Verify U-Boot/TF-A handoff conventions using [U-Boot Rockchip documentation](https://docs.u-boot.org/en/latest/board/rockchip/rockchip.html). Pin exact source revisions before deriving register definitions.

## Subsystem boundaries

- `platform/rk3588/`: Rockchip discovery and platform support (planned).
- `kernel/shim/`: handoff and early execution; retain existing BCM2712 defaults.
- `kernel/pack.py`: board-specific memory map and device-tree assembly (planned).
- `drivers/`: staged UART, interrupt, storage, USB, Ethernet and display work.
- `graphics/`: preserve existing V3D backend; separately evaluate Mali G610 and [Mesa Panfrost/PanVK](https://docs.mesa3d.org/drivers/panfrost.html).

A 64-bit ARM instruction set alone does not establish compatibility. Verify CPU topology, exception level, memory placement, timer frequency, interrupt controller, DMA/IOMMU, peripheral clocks and resets independently.

## Safety and licensing

Use a spare test drive and retain a known-good Linux boot medium. Do not write internal SPI flash during initial diagnostics. Keep secrets, lab logs with identifiers, Apple software, vendor firmware and generated boot images out of version control. Preserve Pectin's MIT license, contributor notices and third-party terms. Apple's macOS software license restricts non-Apple hardware use; this repository is an open-source platform research effort, not a redistribution of macOS. No attempt to weaken signature enforcement or emulate hardware-backed security is part of M0/M1.

Upstream: [Cosmo/pectin](https://github.com/Cosmo/pectin), including [Orange Pi request #50](https://github.com/Cosmo/pectin/issues/50). Keep patches narrowly scoped and share validated, license-compatible general platform improvements upstream when appropriate.
