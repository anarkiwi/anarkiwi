# Josh Bailey · [@anarkiwi](https://github.com/anarkiwi)

Networks, radios, Tesla coils, and 8-bit sound. Wellington, NZ · [vandervecken.com](https://www.vandervecken.com)

Engineer/experimenter — 14 yrs at Google (network research/SDN), independent since 2019; consultant + hardware hacker. `Python · C · C++ · Go · Rust · 6502/68HC11 asm · VHDL · LiteX/Migen`

| Theme | Start with |
| --- | --- |
| [Networking & SDN](#networking--sdn) | [FAUCET](https://github.com/faucetsdn/faucet), [dovesnap](https://github.com/anarkiwi/dovesnap), [colatrl](https://github.com/colatrl/colatrl) |
| [RF, SDR & radar](#rf-sdr--radar) | [gamutRF](https://github.com/IQTLabs/gamutRF), [samples2djidroneid](https://github.com/anarkiwi/samples2djidroneid), [canny-valley](https://github.com/anarkiwi/canny-valley) |
| [Tesla coils & instruments](#tesla-coils--instruments) | [chime_red2](https://github.com/anarkiwi/chime_red2), [third-light](https://github.com/anarkiwi/third-light) |
| [Video, vector & display](#video-vector--display) | [rutt-etra-cv2](https://github.com/anarkiwi/rutt-etra-cv2), [vekterm](https://github.com/anarkiwi/vekterm) |
| [FPGA](#fpga) | [reefervole](https://github.com/anarkiwi/reefervole) |
| [6502 reverse engineering](#6502-reverse-engineering) | [deity-informant](https://github.com/anarkiwi/deity-informant), [jennings](https://github.com/anarkiwi/jennings), [vagrant-moses](https://github.com/anarkiwi/vagrant-moses) |
| [Other CPUs & emulation](#other-cpus--emulation) | [m68hc11](https://github.com/anarkiwi/m68hc11), [pyvacs](https://github.com/anarkiwi/pyvacs) |
| [KIM-1](#kim-1) | [kimdos](https://github.com/anarkiwi/kimdos), [kimformer](https://github.com/anarkiwi/kimformer) |
| [C64 hardware & software](#c64-hardware--software) | [Vessel](https://github.com/anarkiwi/vessel), [asid-vice](https://github.com/anarkiwi/asid-vice), [ulytiterm](https://github.com/anarkiwi/ulytiterm) |
| [SID music: formats & analysis](#sid-music-formats--analysis) | [unitracker](https://github.com/anarkiwi/unitracker), [pygoattracker](https://github.com/anarkiwi/pygoattracker), [desidulate](https://github.com/anarkiwi/desidulate) |
| [ML & GPU builds](#ml--gpu-builds) | [sentinel-solver](https://github.com/anarkiwi/sentinel-solver), [jetson-pytorch](https://github.com/anarkiwi/jetson-pytorch) |
| [Agentic coding & code quality](#agentic-coding--code-quality) | [pysayme](https://github.com/anarkiwi/pysayme), [pyteastrainer](https://github.com/anarkiwi/pyteastrainer) |
| [Containers & infrastructure](#containers--infrastructure) | [docker-mos-llvm-sdk](https://github.com/anarkiwi/docker-mos-llvm-sdk), [dependabot-merger](https://github.com/anarkiwi/dependabot-merger) |
| [Writing](#writing) | [*Faucet: Deploying SDN in the Enterprise*](https://queue.acm.org/detail.cfm?id=3015763) |

## Networking & SDN
- [FAUCET](https://github.com/faucetsdn/faucet) — production OpenFlow controller; founding contributor. Deployed/cited by [NATO STO coalition tactical networks](https://www.sto.nato.int/document/a-software-defined-networking-architecture-for-coalition-tactical-military-networks/) (ICMCIS 2025), [Sandia National Laboratories](https://conference.faucet.nz/assets/files/Timothy+Toole+-+FAUCET+at+Sandia+National+Laboratories.pdf) (2019), [IQT Labs *Defensive 5G*](https://forum.defcon.org/filedata/fetch?id=243179&d=1660004109) (DEF CON 30, 2022)
- [dovesnap](https://github.com/anarkiwi/dovesnap) — Docker OVS network plugin for FAUCET
- [faucetconfrpc](https://github.com/anarkiwi/faucetconfrpc) — RPC for FAUCET config files
- [pipette](https://github.com/anarkiwi/pipette) — SDN/NFV coprocessor controller (archived)
- [notnicetcp](https://github.com/anarkiwi/notnicetcp) — eBPF coprocessor that degrades TCP (archived)
- [colatrl](https://github.com/colatrl/colatrl) — eBPF [CLAT](https://datatracker.ietf.org/doc/html/rfc6877)/464XLAT, originally by Maciej Żenczykowski
- [tshark2pandas](https://github.com/anarkiwi/tshark2pandas) — tshark JSON straight into pandas
- [docker-openvpn](https://github.com/anarkiwi/docker-openvpn) — thin, config-mounted OpenVPN server image
- [google-quagga](https://github.com/anarkiwi/google-quagga), [opensource-lsr](https://github.com/anarkiwi/opensource-lsr) — Google Code exports
- [Wireshark](https://www.wireshark.org) — contributor (IPDC dissector, Lucent/Ascend trace parsing)

## RF, SDR & radar
- [gamutRF](https://github.com/IQTLabs/gamutRF) — SDR scanner/collector with RF signal classification; maintainer
- [sdrstream](https://github.com/anarkiwi/sdrstream) — daemon that owns SDRs and streams samples over ZeroMQ/rtl_tcp, controlled by gRPC
- [samples2djidroneid](https://github.com/anarkiwi/samples2djidroneid) — decode DJI DroneID from I/Q samples
- [canny-valley](https://github.com/anarkiwi/canny-valley) — Linux control, signal processing and rail SAR imaging for a 2.4 GHz FMCW radar kit
- [pic2iq](https://github.com/anarkiwi/pic2iq) — images as I/Q samples whose spectrogram shows the image
- [pysigsaly](https://github.com/anarkiwi/pysigsaly) — emulator of SIGSALY, Bell Labs' 1943 digital secure voice system
- [grclyify](https://github.com/anarkiwi/grclyify) — CLI variable overrides and runtime caps for generated GNU Radio flowgraphs
- [mt_rx_samples_to_file](https://github.com/anarkiwi/mt_rx_samples_to_file) — threaded UHD sample recorder (archived; now [uhd_sample_recorder](https://github.com/IQTLabs/uhd_sample_recorder))
- [gamutrf-deps](https://github.com/anarkiwi/gamutrf-deps) — gamutRF dependencies (archived)
- [pysim-docker](https://github.com/anarkiwi/pysim-docker) — pySim in Docker

## Tesla coils & instruments
- [chime_red2](https://github.com/anarkiwi/chime_red2) — CHIME RED II, a MIDI-driven musical Tesla coil controller
- [midivoder](https://github.com/anarkiwi/midivoder) — voice to multi-channel MIDI vocoder, sings through the coil
- [third-light](https://github.com/anarkiwi/third-light) — SSTC/DRSSTC/QCW multiphysics simulator, CUDA-accelerated
- [lharpsensor](https://github.com/anarkiwi/lharpsensor) — laser harp time-of-flight sensor firmware
- [Malaria](https://github.com/anarkiwi/Malaria) — multiprocessing with Mozzi across Arduinos on a PCM bus
- [sp0256-al2-driver](https://github.com/anarkiwi/sp0256-al2-driver) — serial driver for the SP0256A-AL2 speech chip
- [NixieBeta4](https://github.com/anarkiwi/NixieBeta4) — archive of the Ogi Lumen Nixie driver
- [hilps2](https://github.com/anarkiwi/hilps2) — HP-HIL to PS/2 converter

## Video, vector & display
- [rutt-etra-cv2](https://github.com/anarkiwi/rutt-etra-cv2) — Rutt/Etra scan processor rendering to video, oscilloscope XY audio or laser
- [nbtvencoder](https://github.com/anarkiwi/nbtvencoder) — software televisor: NBTV encode/decode to WAV
- [pyvmancer](https://github.com/anarkiwi/pyvmancer) — Python driver for the LZX Videomancer
- [syncsummoner](https://github.com/anarkiwi/syncsummoner) — Videomancer characterization and generative offline video
- [vekterm](https://github.com/anarkiwi/vekterm) — baremetal PiTrex receiver drawing USB-DVG/vecterm vectors on a real Vectrex
- [pyvterm](https://github.com/anarkiwi/pyvterm) — drives a PiTrex/Vectrex from Python over serial
- [pyiglasses](https://github.com/anarkiwi/pyiglasses) — drivers for the 1995 Virtual i-O i-glasses! HMD: 3D video encoder, head tracker
- [camgrab](https://github.com/anarkiwi/camgrab) — grab and annotate RTSP camera snapshots
- [docker-nv-optical](https://github.com/anarkiwi/docker-nv-optical) — CUDA images for GPU video: FFmpeg with NVENC/NVDEC, OpenCV
- [cv2-cuda-test](https://github.com/anarkiwi/cv2-cuda-test) — builds OpenCV with CUDA and smoke-tests GPU support

## FPGA
- [reefervole](https://github.com/anarkiwi/reefervole) — LiteX dev framework for the Colorlight 5A-75B (Lattice ECP5), all-open-source flow
- [c0neify](https://github.com/anarkiwi/c0neify) — DeMiSTify target so MiST cores run on the Commodore One

## 6502 reverse engineering
- [deity-informant](https://github.com/anarkiwi/deity-informant) — NMOS 6510 toolkit: P-Code with illegal opcodes, Ghidra SLEIGH module, VM, machine code to structured C99
- [jennings](https://github.com/anarkiwi/jennings) — py65-compatible MPU and assembler, cycle-exact illegal opcodes on a native core
- [cloudchaymber](https://github.com/anarkiwi/cloudchaymber) — 6502/6510 instruction semantics and value flow, Rust core
- [awhbitahl](https://github.com/anarkiwi/awhbitahl) — observation, orbits and certification of repeatedly called routines; code coverage
- [darc-cyty](https://github.com/anarkiwi/darc-cyty) — memory model of a program from certified run facts: tables, records, self-modified cells
- [dejennings](https://github.com/anarkiwi/dejennings) — disassembler to ACME source that reassembles to the same bytes
- [jennings-handler](https://github.com/anarkiwi/jennings-handler) — C64 reverse-engineering app composing the libraries above
- [stairclymer](https://github.com/anarkiwi/stairclymer) — superoptimiser: enumerative search (numpy/CUDA), proved with z3
- [vagrant-moses](https://github.com/anarkiwi/vagrant-moses) — standalone C64 machine model: VIC-II, CIAs, cycle-exact 6510, KERNAL traps, media extraction
- [gravity-inversion](https://github.com/anarkiwi/gravity-inversion) — SID playroutines translated from machine code to C, register-write exact
- [pydexomizer](https://github.com/anarkiwi/pydexomizer) — pure-Python exomizer decruncher
- [undefmon](https://github.com/anarkiwi/undefmon) — byte-exact annotated disassembly of the defMON tracker
- [undubcrt](https://github.com/anarkiwi/undubcrt) — control map and reverse engineering of the dubcrt cartridge
- [nybulah](https://github.com/anarkiwi/nybulah) — raw-track imaging/writing of copy-protected disks on 1541/1571/1581 drives

## Other CPUs & emulation
- [m68hc11](https://github.com/anarkiwi/m68hc11) — cycle-counting 68HC11 emulator
- [pyvacs](https://github.com/anarkiwi/pyvacs) — Signetics 2650 assembler, disassembler and emulator
- [docker-fs-uae](https://github.com/anarkiwi/docker-fs-uae) — FS-UAE Amiga emulator and launcher in a container
- [pocketrechip](https://github.com/anarkiwi/pocketrechip) — reflash a NextThing PocketCHIP with current Debian

## KIM-1
- [kimtape](https://github.com/anarkiwi/kimtape) — "tape" loader for PAL-II KIM-1 replicas
- [kimdos](https://github.com/anarkiwi/kimdos) — Commodore IEC disk access library and shell, with JiffyDOS
- [kimformer](https://github.com/anarkiwi/kimformer) — Z-machine interpreter: plays Zork from SD card
- [kimulator](https://github.com/anarkiwi/kimulator) — KIM-1 simulator with an IEC disk drive model

## C64 hardware & software
- [Vessel](https://github.com/anarkiwi/vessel) — high-performance user-port MIDI interface
- [vmp](https://github.com/anarkiwi/vmp) — Vessel MIDI Player: the C64 as a multi-channel MIDI synth
- [vap](https://github.com/anarkiwi/vap) — Vessel ASID Player: remote SID register access over MIDI SysEx
- [vvf](https://github.com/anarkiwi/vvf) — MIDI-controllable port of Vicficken
- [vesselasid](https://github.com/anarkiwi/vesselasid) — Python ASID client with remote code execution extensions
- [defmonv](https://github.com/anarkiwi/defmonv) — patches defMON to be a MIDI clock master over Vessel
- [midi2c64joy](https://github.com/anarkiwi/midi2c64joy) — MIDI to joystick adapter
- [ulytiterm](https://github.com/anarkiwi/ulytiterm) — VT102/ANSI terminal over Ultimate TCP or a 6551 ACIA, with REU scrollback
- [asid-vice](https://github.com/anarkiwi/asid-vice) — VICE with ASID support
- [revice](https://github.com/anarkiwi/revice) — asid-vice's features as VICE-independent, unit-tested C libraries
- [vice-driver](https://github.com/anarkiwi/vice-driver) — automation framework for C64 programs under VICE
- [sidwizard-driver](https://github.com/anarkiwi/sidwizard-driver), [defmon-driver](https://github.com/anarkiwi/defmon-driver) — drive SID-Wizard and defMON under VICE
- [headlessvice](https://github.com/anarkiwi/headlessvice) — Docker image for headless VICE
- [sid-wizard](https://github.com/anarkiwi/sid-wizard) — fork of the SID-Wizard tracker
- [pynuvie](https://github.com/anarkiwi/pynuvie) — read, write and encode NUVIE REU video files
- [wav2tapsp](https://github.com/anarkiwi/wav2tapsp) — cassette WAV recordings to `.tap`
- [docker-opencbm](https://github.com/anarkiwi/docker-opencbm) — OpenCBM with ZoomFloppy support in a container

## SID music: formats & analysis
- [unitracker](https://github.com/anarkiwi/unitracker) — lifts tunes from any supported tracker to a player-agnostic document, with a generic optimiser
- [unitracker-grammar](https://github.com/anarkiwi/unitracker-grammar) — Lark grammar, parser and expression language for the document
- [unitracker-player](https://github.com/anarkiwi/unitracker-player) — plays documents to SID register frames and builds `.sid` files
- [unitracker-learn](https://github.com/anarkiwi/unitracker-learn) — language model learnability, tokenization and grammar-constrained decoding
- [pysidtracker](https://github.com/anarkiwi/pysidtracker) — shared base for the tracker parsers; playroutine detection by emulation
- Pure-Python tracker readers/players: [pygoattracker](https://github.com/anarkiwi/pygoattracker) (GoatTracker 2), [pysidwizard](https://github.com/anarkiwi/pysidwizard) (SID-Wizard), [pydefmon](https://github.com/anarkiwi/pydefmon) (defMON), [pymusicassembler](https://github.com/anarkiwi/pymusicassembler) (Music Assembler), [pydmcsid](https://github.com/anarkiwi/pydmcsid) (DMC), [pyjch](https://github.com/anarkiwi/pyjch) (JCH NewPlayer), [pysoundmonitor](https://github.com/anarkiwi/pysoundmonitor) (SoundMonitor), [pyfuturecomposer](https://github.com/anarkiwi/pyfuturecomposer) (FutureComposer)
- [pypsid](https://github.com/anarkiwi/pypsid) — read, write and check PSID/RSID `.sid` files
- [hvsc-tracker-catalog](https://github.com/anarkiwi/hvsc-tracker-catalog) — which tracker or playroutine made each HVSC tune
- [pylibresidfp](https://github.com/anarkiwi/pylibresidfp) — pybind11 binding of the reSIDfp SID emulator
- [sidtrace](https://github.com/anarkiwi/sidtrace) — sidplayfp with cycle-annotated SID write logging
- [docker-sidplayfp](https://github.com/anarkiwi/docker-sidplayfp) — sidplayfp as a container image
- [sid-digi](https://github.com/anarkiwi/sid-digi) — reference for SID sample playback techniques
- [pysidstation](https://github.com/anarkiwi/pysidstation) — Elektron SidStation patch reader/writer
- [desidulate](https://github.com/anarkiwi/desidulate) — pandas-based tools for analyzing SID register logs (archived)

## ML & GPU builds
- [sentinel-solver](https://github.com/anarkiwi/sentinel-solver) — ROM-faithful model and search player for *The Sentinel*
- [jetson-pytorch](https://github.com/anarkiwi/jetson-pytorch), [jetson-triton](https://github.com/anarkiwi/jetson-triton) — PyTorch and Triton wheels and images for NVIDIA Jetson Orin
- [xpu-pytorch](https://github.com/anarkiwi/xpu-pytorch) — PyTorch image for Intel XPU GPUs

## Agentic coding & code quality
- [claude](https://github.com/anarkiwi/claude) — containerized Claude Code with PreToolUse guard hooks
- [openagent](https://github.com/anarkiwi/openagent) — containerized opencode sessions on a local Ollama server, with guard hooks
- [pysayme](https://github.com/anarkiwi/pysayme) — finds project code that duplicates what its dependencies already export
- [pyteastrainer](https://github.com/anarkiwi/pyteastrainer) — pytest plugin that fails redundant or slow tests; minimal suite by integer program
- [virtuous-cycles](https://github.com/anarkiwi/virtuous-cycles) — ratchet for numeric code metrics against committed budgets
- [wayward-eagle](https://github.com/anarkiwi/wayward-eagle) — lowers the cognitive complexity of C functions, preserving behaviour
- [dependabot-merger](https://github.com/anarkiwi/dependabot-merger) — parallel auto-merger for low-risk Dependabot PRs

## Containers & infrastructure
- [docker-mos-llvm-sdk](https://github.com/anarkiwi/docker-mos-llvm-sdk) — llvm-mos 6502 cross compiler SDK
- [docker-arduino-ide](https://github.com/anarkiwi/docker-arduino-ide), [docker-kingstvis](https://github.com/anarkiwi/docker-kingstvis) — Arduino IDE 2 and KingstVIS logic analyzer software over VNC/X11
- [docker-android-sdk](https://github.com/anarkiwi/docker-android-sdk) — Android SDK command line tools and emulator
- [docker-ssh](https://github.com/anarkiwi/docker-ssh) — minimal Alpine ssh client image
- [docker-apt-cacher-ng](https://github.com/anarkiwi/docker-apt-cacher-ng), [cache-warmer](https://github.com/anarkiwi/cache-warmer) — apt-cacher-ng image and scheduled cache warmer
- [bespokeprompusher](https://github.com/anarkiwi/bespokeprompusher) — polls SNMP, UPS, solar, router and PDU devices into a Prometheus Pushgateway
- [sleepypid](https://github.com/anarkiwi/sleepypid) — Sleepy Pi power-management daemon and firmware with Prometheus metrics
- [confused](https://github.com/anarkiwi/confused) — FUSE filesystem confuser (archived)
- [atomgccpuzzle](https://github.com/anarkiwi/atomgccpuzzle) — reproducer for an Ubuntu gcc-9 bug (archived)
- [pscream](https://github.com/anarkiwi/pscream) — BST prime number generator

## Writing
- Bailey & Stuart, *Faucet: Deploying SDN in the Enterprise*, [Communications of the ACM / ACM Queue](https://queue.acm.org/detail.cfm?id=3015763), Jan 2017.
- Bailey, Pemberton, Linton, Pelsser, Bush, *Enforcing RPKI-based routing policy on the data plane at an internet exchange*, [HotSDN @ SIGCOMM 2014](https://dblp.org/db/conf/sigcomm/hotsdn2014.html).
- Stringer, Pemberton, Fu, Lorier, Nelson, Bailey, Corrêa, Rothenberg, *Cardigan: SDN distributed routing fabric going live at an Internet exchange*, [IEEE ISCC 2014](https://doi.org/10.1109/ISCC.2014.6912501).
- Long, Bailey, McVay, Carnegie, Kapur, *Improving the Musical Expressiveness of Tesla Coils with Software*, [ICMC 2015](https://www.semanticscholar.org/paper/205c66faef57441520eb0adc9bb83984d3388042).
