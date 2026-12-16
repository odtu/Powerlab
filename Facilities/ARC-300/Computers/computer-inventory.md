## Introduction ##

These are the PowerLab computers that lab members can use, either at the desk or over Remote Desktop. How to connect to them from your own computer is explained in [remote-desktop-connection.md](./remote-desktop-connection.md).

IP addresses, user names and passwords are intentionally **not** written here, since this repository is public. To get access, contact Metin Özdemir (see the *Contact* section of the guide).

*Last updated: December 2026*

### Computers ###

| Computer | Processor | Cores / Threads | RAM | Graphics card | Storage | Windows | Remote Desktop |
|:---------|:----------|:---------------:|:----|:--------------|:--------|:--------|:--------------:|
| DESKTOP-22577QG | AMD Ryzen 9, 16 cores (model ?) | 16 / 32 | 64 GB DDR5 | NVIDIA RTX A2000 | 250 GB NVMe SSD + 2 TB HDD | Windows 11 | Yes |
| DESKTOP-M2H1VFP | Intel Core i7-9700K | 8 / 8 | 64 GB DDR4-2667 | AMD Radeon RX 580 (8 GB) | 1 TB NVMe SSD + 1 TB HDD | Windows 10 | No |
| DESKTOP-LH86NRH | Intel Core i7-9700K | 8 / 8 | 32 GB DDR4-2400 | AMD Radeon RX 580 (8 GB) | 250 GB NVMe SSD + 1 TB HDD | Windows 10 | Possible |
| ARC300 (mini PC) | Intel Core i7-8700T | 6 / 12 | 8 GB DDR4 | none (integrated graphics) | 256 GB SSD | ? | ? |
| DESKTOP-SHNQDVA | Intel Core i5-6400 | 4 / 4 | 16 GB | none (integrated graphics) | 500 GB SSD | Windows 10 Home | No |
| DESKTOP-GKCT7UJ | Intel Core i7-3770 | 4 / 8 | 16 GB DDR3 | AMD FirePro V3900 (1 GB) | 500 GB SSD | Windows 10 | Possible |
| DESKTOP-TUT7480 | Intel Core i5-4570 | 4 / 4 | 16 GB DDR3-1600 | AMD Radeon HD 5450 (1 GB) | 500 GB SSD | Windows 10 Pro | Possible |
| DESKTOP-OQT5Q25 | Intel Core i5-4570 | 4 / 4 | 8 GB DDR3 | AMD Radeon HD 5450 (1 GB) | 500 GB SSD + 500 GB HDD | Windows 10 | Possible |

- **Remote Desktop:** *Yes* = set up and tested; *Possible* = the Windows edition supports it, but it is not set up yet; *No* = Windows Home cannot accept Remote Desktop connections or the computer is in use.
- **?** = not checked yet.
- The computers are listed roughly from the most to the least powerful. DESKTOP-22577QG is the only computer with an NVIDIA (CUDA) graphics card.

### Processor details ###

| Computer | Motherboard / system | Processor generation | Base / turbo clock | L3 cache | TDP | Vector instructions | Integrated graphics |
|:---------|:---------------------|:---------------------|:------------------:|:--------:|:---:|:--------------------|:--------------------|
| DESKTOP-22577QG | ASUS PRIME X670 series (AM5) | AMD Zen 4 / Zen 5 (?) | ? | ? | ? | AVX2, FMA3, AVX-512 | AMD Radeon Graphics |
| DESKTOP-M2H1VFP | MSI (MS-7B48) | Coffee Lake Refresh (9th gen) | 3.6 / 4.9 GHz | 12 MB | 95 W | AVX2, FMA3 | Intel UHD Graphics 630 |
| DESKTOP-LH86NRH | MSI Z390-A PRO | Coffee Lake Refresh (9th gen) | 3.6 / 4.9 GHz | 12 MB | 95 W | AVX2, FMA3 | Intel UHD Graphics 630 |
| ARC300 (mini PC) | ? | Coffee Lake (8th gen) | 2.4 / 4.0 GHz | 12 MB | 35 W | AVX2, FMA3 | Intel UHD Graphics 630 |
| DESKTOP-SHNQDVA | ? | Skylake (6th gen) | 2.7 / 3.3 GHz | 6 MB | 65 W | AVX2, FMA3 | Intel HD Graphics 530 |
| DESKTOP-GKCT7UJ | BM6875 / BM6675 / BP6375 | Ivy Bridge (3rd gen) | 3.4 / 3.9 GHz | 8 MB | 77 W | AVX | Intel HD Graphics 4000 |
| DESKTOP-TUT7480 | ? | Haswell (4th gen) | 3.2 / 3.6 GHz | 6 MB | 84 W | AVX2, FMA3 | Intel HD Graphics 4600 |
| DESKTOP-OQT5Q25 | ASUS BM1AF / BP1AF / BM6AF (Intel B85) | Haswell (4th gen) | 3.2 / 3.6 GHz | 6 MB | 84 W | AVX2, FMA3 | Intel HD Graphics 4600 |

The exact Ryzen 9 model of DESKTOP-22577QG (7950X, 7950X3D, 9950X or 9950X3D) is not confirmed yet; it can be read from the BIOS or from Task Manager.

Processor data: Intel ARK and the TechPowerUp CPU database. Computer data: Windows *About* page, Task Manager, `dxdiag` and BIOS screens.

*Metin Özdemir 2026*
