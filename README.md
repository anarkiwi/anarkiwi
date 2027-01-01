# Josh Bailey · [@anarkiwi](https://github.com/anarkiwi)

Networks, radios, Tesla coils, and 8-bit sound. Wellington, NZ · [vandervecken.com](https://www.vandervecken.com)

Engineer/experimenter — 14 yrs at Google (network research/SDN), independent since 2019; consultant + hardware hacker.

### Selected writing
- Bailey & Stuart, *Faucet: Deploying SDN in the Enterprise*, [Communications of the ACM / ACM Queue](https://queue.acm.org/detail.cfm?id=3015763), Jan 2017.
- Bailey, Pemberton, Linton, Pelsser, Bush, *Enforcing RPKI-based routing policy on the data plane at an internet exchange*, [HotSDN @ SIGCOMM 2014](https://dblp.org/db/conf/sigcomm/hotsdn2014.html).
- Stringer, Pemberton, Fu, Lorier, Nelson, Bailey, Corrêa, Rothenberg, *Cardigan: SDN distributed routing fabric going live at an Internet exchange*, [IEEE ISCC 2014](https://doi.org/10.1109/ISCC.2014.6912501).
- Rothenberg, Chua, Bailey, Winter, Corrêa, de Lucena, Salvador, Nadeau, *When Open Source Meets Network Control Planes*, [IEEE Computer 47(11)](https://doi.org/10.1109/MC.2014.340), Nov 2014.
- Feamster, Rexford, Shenker, Levin, Clark, Bailey, *SDX: A Software Defined Internet Exchange*, [Open Networking Summit 2013](https://www.cs.princeton.edu/~jrex/papers/sdx-ons13.pdf).
- Long, Bailey, McVay, Carnegie, Kapur, *Improving the Musical Expressiveness of Tesla Coils with Software*, [ICMC 2015](https://www.semanticscholar.org/paper/205c66faef57441520eb0adc9bb83984d3388042).
- Lentczner, Bailey, Cen, Bennett, *Systems and methods for externalizing network functions via packet trunking*, [US Patent 10,122,629](https://patents.google.com/patent/US10122629B2/en) (also [EP 3136654 B1](https://patents.google.com/patent/EP3136654B1/en)), Google, granted 2018.

### Selected talks
- INDIS morning keynote on FAUCET, [SC18](https://sc18.supercomputing.org/proceedings/workshops/workshop_pages/pec285.html), Nov 2018.
- *8 bit control of high voltage for musical purposes*, [Kawaiicon 2019](https://2019.kiwicon.org/talks/8-bit-music.html).
- *Making coils more musical*, [Chaos Communication Camp 2015](https://media.ccc.de/v/camp2015-6710-making_coils_more_musical).

### Selected references
FAUCET deployed or cited by:
- NATO STO, [*A Software Defined Networking Architecture for Coalition Tactical Military Networks*](https://www.sto.nato.int/document/a-software-defined-networking-architecture-for-coalition-tactical-military-networks/), ICMCIS 2025.
- Sandia National Laboratories, [*FAUCET at Sandia National Laboratories*](https://conference.faucet.nz/assets/files/Timothy+Toole+-+FAUCET+at+Sandia+National+Laboratories.pdf), 2019.
- IQT Labs, [*Defensive 5G*](https://forum.defcon.org/filedata/fetch?id=243179&d=1660004109), DEF CON 30, 2022.

Software defined exchanges (SDX), participant or acknowledged in:
- NSF/DOE/NITRD, [*Operationalization of Software-Defined Networks (SDN) Program Review*](https://www.nitrd.gov/pubs/SDN_Program_Review_Report_2013.pdf), directed by OSTP, Dec 2013.
- Antichi et al., [*ENDEAVOUR: A Scalable SDN Architecture for Real-World IXPs*](https://mcanini.github.io/papers/endeavour.jsac.pdf), IEEE JSAC, 2017.
- Chiesa et al., [*SIXPACK: Securing Internet eXchange Points Against Curious onlooKers*](https://mcanini.github.io/papers/sixpack.conext17.pdf), CoNEXT 2017.

desidulate used by:
- Heinze, [*Inside the High Voltage SID Collection: An Exploratory Stylometric Analysis of Commodore 64-Based Chiptune Music*](https://research.sonjaheinze.de/), M.Sc. thesis, Universität Leipzig, 2025.

Tesla coils:
- Goto80, [*Son Ionic*](https://goto8o.bandcamp.com/album/son-ionic-data997), protoDATA, 2018: C64 and Tesla coil album, recorded live in Wellington with CHIME RED.
- RNZ Saturday Morning, [*Josh Bailey: electric music maker*](https://www.rnz.co.nz/national/programmes/saturday/audio/2018736341/josh-bailey-electric-music-maker), Feb 2020.

<!-- research-areas:start -->
### Research areas
- [Reverse engineering and embedded development](#reverse-engineering-and-embedded-development)
  - [jennings suite: high-performance 6502 with illegal opcodes](#jennings-suite-high-performance-6502-with-illegal-opcodes)
  - [Deity Informant: 6502, 6510 and Z80 to C](#deity-informant-6502-6510-and-z80-to-c)
  - [Commodore 64](#commodore-64)
  - [KIM-1](#kim-1)
  - [Other machines and CPUs](#other-machines-and-cpus)
  - [Game solvers](#game-solvers)
- [Computer music and sound synthesis](#computer-music-and-sound-synthesis)
  - [Vessel C64 MIDI interface](#vessel-c64-midi-interface)
  - [SID trackers and players](#sid-trackers-and-players)
  - [Tesla coils](#tesla-coils)
  - [Speech](#speech)
- [Software defined networking](#software-defined-networking)
  - [FAUCET](#faucet)
  - [Tools](#tools)
- [Infrastructure and monitoring](#infrastructure-and-monitoring)
- [RF, SDR and radar](#rf-sdr-and-radar)
- [Video synthesis and FPGA](#video-synthesis-and-fpga)
  - [FPGA](#fpga)
  - [Video](#video)
  - [Vectrex](#vectrex)
- [Agentic software engineering](#agentic-software-engineering)
  - [Agent containers and guards](#agent-containers-and-guards)
  - [Code quality](#code-quality)
  - [Experiment and compute management](#experiment-and-compute-management)
- [Archived projects](#archived-projects)

### Reverse engineering and embedded development
#### jennings suite: high-performance 6502 with illegal opcodes
- [jennings](https://github.com/anarkiwi/jennings) — High-performance py65-compatible 6502/6510 MPU and assembler with cycle-exact illegal opcodes
- [dejennings](https://github.com/anarkiwi/dejennings) — 6502/6510 disassembler for C64 programs, with source that reassembles to the same bytes
- [jennings-handler](https://github.com/anarkiwi/jennings-handler) — C64 reverse-engineering app: disassemble, run, debug and trace programs, SID tunes and media
- [c-clearly](https://github.com/anarkiwi/c-clearly) — Machine-independent C readability rewrites and census
- [vagrant-moses](https://github.com/anarkiwi/vagrant-moses) — Standalone C64 machine model: memory map, banked bus, VIC-II, CIAs, cycle-exact 6510, KERNAL traps
- [stairclymer](https://github.com/anarkiwi/stairclymer) — 6502 superoptimiser over cloudchaymber's semantics
- [gravity-inversion](https://github.com/anarkiwi/gravity-inversion) — C64 SID playroutines lifted to C
#### Deity Informant: 6502, 6510 and Z80 to C
- [deity-informant](https://github.com/anarkiwi/deity-informant) — Analyzes NMOS 6502, 6510 and Z80 machine code and translates it to C99 through a shared intermediate representation
- [deity-informant-ir](https://github.com/anarkiwi/deity-informant-ir) — Typed program snapshots for exchanging instruction effects, execution evidence and analysis between Rust and Python
- [deity-informant-6502](https://github.com/anarkiwi/deity-informant-6502) — NMOS 6502 and 6510 instruction templates, reference execution and data dependencies for Deity Informant in Rust and Python
- [deity-informant-z80](https://github.com/anarkiwi/deity-informant-z80) — Instruction effects and ordered access sites for a subset of the Z80 in Deity Informant IR
- [deity-informant-6809](https://github.com/anarkiwi/deity-informant-6809) — 6809 instruction effects for Deity Informant IR
- [deity-informant-68000](https://github.com/anarkiwi/deity-informant-68000) — 68000 instruction effects for Deity Informant IR
- [deity-informant-evidence](https://github.com/anarkiwi/deity-informant-evidence) — Collect execution traces, certify repeated calls and combine paths for machine-code lifting
- [deity-informant-analysis](https://github.com/anarkiwi/deity-informant-analysis) — Dataflow analysis, graph traversal and integer domains for Rust and Python
- [deity-informant-memory](https://github.com/anarkiwi/deity-informant-memory) — Recover memory objects, record fields and dispatch tables from program execution evidence
- [deity-informant-emitc](https://github.com/anarkiwi/deity-informant-emitc) — C99 compiler for integer MLIR with explicit control flow, with optional header and source map generation
#### Commodore 64
- [ulytiterm](https://github.com/anarkiwi/ulytiterm) — VT102/ANSI terminal for the C64 over Ultimate II+ TCP or a 6551 ACIA, with REU scrollback
- [asid-vice](https://github.com/anarkiwi/asid-vice) — VICE C64 emulator with ASID support
- [revice](https://github.com/anarkiwi/revice) — asid-vice's custom VICE features as reusable, independently tested C libraries
- [nybulah](https://github.com/anarkiwi/nybulah) — Raw-track imaging and writing of copy-protected disks on Commodore 1541/1571/1581 drives
- [xumer](https://github.com/anarkiwi/xumer) — Clean-room ZoomFloppy firmware and Python host library for Commodore 1541/1571/1581 drives
- [undefmon](https://github.com/anarkiwi/undefmon) — Annotated, reassemblable disassembly of the defMON C64 music editor
- [undubcrt](https://github.com/anarkiwi/undubcrt) — Control map and reverse engineering of the dubcrt Magic Desk C64 cartridge
- [pydexomizer](https://github.com/anarkiwi/pydexomizer) — Pure-Python decompressor for Commodore exomizer data
- [pynuvie](https://github.com/anarkiwi/pynuvie) — Pure-Python reader, writer and encoder for C64 NUVIE REU video files
- [wav2tapsp](https://github.com/anarkiwi/wav2tapsp) — Converter from WAV recordings of C64 cassette tapes to .tap files
- [vice-driver](https://github.com/anarkiwi/vice-driver) — Python automation framework for driving C64 applications under VICE
- [headlessvice](https://github.com/anarkiwi/headlessvice) — Docker image for headless VICE
- [u2pctl](https://github.com/anarkiwi/u2pctl) — Manage 1541 Ultimate-II+ cartridges over Ethernet: discovery, configuration, files, drives and firmware staging
#### KIM-1
- [kimtape](https://github.com/anarkiwi/kimtape) — Paper-tape loader over the stock monitor for KIM-1 replicas
- [kimdos](https://github.com/anarkiwi/kimdos) — Commodore IEC disk library and shell for the KIM-1: 1541/SD2IEC drives, with JiffyDOS
- [kimformer](https://github.com/anarkiwi/kimformer) — Z-machine interpreter for the KIM-1: plays Zork and other v3/4/5/8 stories from SD card
- [kimulator](https://github.com/anarkiwi/kimulator) — KIM-1 simulator on the jennings 6502, with a Commodore IEC disk drive model
#### Other machines and CPUs
- [m68hc11](https://github.com/anarkiwi/m68hc11) — Cycle-counting 68HC11 emulator
- [pyvacs](https://github.com/anarkiwi/pyvacs) — Signetics 2650 assembler and disassembler
- [amirebound](https://github.com/anarkiwi/amirebound) — AmigaOS 3.2 flash image builder from licensed installation media
- [fpu060](https://github.com/anarkiwi/fpu060) — Clean-room FPU emulation for 68LC060 Amigas
- [pocketrechip](https://github.com/anarkiwi/pocketrechip) — Reflash tooling to put current Debian on a NextThing PocketCHIP
- [concerto-dev](https://github.com/anarkiwi/concerto-dev) — Atari 7800 development tools for the Concerto flash cartridge: firmware patch, simulator, cartridge tests
- [dezorkify](https://github.com/anarkiwi/dezorkify) — Z-machine disassembler and virtual machine for v3-8 story files, in Rust with Python bindings
- [retrochipmap](https://github.com/anarkiwi/retrochipmap) — Hardware maps of retro machines for Python and Rust: chips, address decoding, banking and video timing
- [retrochipformat](https://github.com/anarkiwi/retrochipformat) — Binary file layouts of retro machines for Python and Rust: cartridge, tape and music files
#### Game solvers
- [sentinel-solver](https://github.com/anarkiwi/sentinel-solver) — Automated solver for Geoff Crammond's The Sentinel
- [invisisolver](https://github.com/anarkiwi/invisisolver) — Solver for V3 Z-machine stories: learns object transitions and checks plans by replay

### Computer music and sound synthesis
#### Vessel C64 MIDI interface
- [vessel](https://github.com/anarkiwi/vessel) — High-performance C64 MIDI interface
- [vmp](https://github.com/anarkiwi/vmp) — Vessel MIDI Player: turns a C64 into a MIDI-controlled SID synthesizer
- [vap](https://github.com/anarkiwi/vap) — Vessel ASID Player: remote SID register access over MIDI SysEx
- [vvf](https://github.com/anarkiwi/vvf) — MIDI-controllable port of Vicficken for Vessel
- [vesselasid](https://github.com/anarkiwi/vesselasid) — Python client for the Elektron ASID protocol, with extensions to run code on a Vessel C64
- [defmonv](https://github.com/anarkiwi/defmonv) — defMON C64 tracker patched to drive Vessel as MIDI clock master
- [sid-wizard-vessel](https://github.com/anarkiwi/sid-wizard-vessel) — SID-Wizard 1.8.7 with external MIDI sync for Vessel
#### SID trackers and players
- [pysidtracker](https://github.com/anarkiwi/pysidtracker) — Shared base for the C64 SID tracker parsers: loads .sid/.prg images, detects packed playroutines
- [pypsid](https://github.com/anarkiwi/pypsid) — PSID/RSID .sid header reader and writer
- [pygoattracker](https://github.com/anarkiwi/pygoattracker) — GoatTracker 2 C64 SID song reader, writer and player
- [pysidwizard](https://github.com/anarkiwi/pysidwizard) — SID-Wizard C64 SID song reader, writer and player
- [pydefmon](https://github.com/anarkiwi/pydefmon) — defMON C64 SID song reader, writer and player
- [pymusicassembler](https://github.com/anarkiwi/pymusicassembler) — Music Assembler C64 SID song reader, writer and player
- [pydmcsid](https://github.com/anarkiwi/pydmcsid) — DMC C64 SID song parser
- [pyfuturecomposer](https://github.com/anarkiwi/pyfuturecomposer) — FutureComposer C64 SID song parser
- [pyjch](https://github.com/anarkiwi/pyjch) — JCH NewPlayer C64 SID song reader and player
- [pysoundmonitor](https://github.com/anarkiwi/pysoundmonitor) — SoundMonitor C64 SID song parser
- [hvsc-tracker-catalog](https://github.com/anarkiwi/hvsc-tracker-catalog) — Catalog of the tracker or playroutine behind each tune in the High Voltage SID Collection
- [defmon-driver](https://github.com/anarkiwi/defmon-driver) — Python automation framework for driving defMON under VICE
- [sidwizard-driver](https://github.com/anarkiwi/sidwizard-driver) — Python harness driving SID-Wizard under VICE to capture per-frame SID register writes
- [sidtrace](https://github.com/anarkiwi/sidtrace) — sidplayfp with cycle-annotated logging of every SID register write
- [pylibresidfp](https://github.com/anarkiwi/pylibresidfp) — Python binding of the reSIDfp SID emulator with state save/restore and a GIL-free render loop
- [pysidstation](https://github.com/anarkiwi/pysidstation) — Elektron SidStation SysEx patch reader and writer
#### Tesla coils
- [chime_red2](https://github.com/anarkiwi/chime_red2) — MIDI-driven musical Tesla coil controller firmware
- [midivoder](https://github.com/anarkiwi/midivoder) — Voice to multi-channel MIDI vocoder, for General MIDI or the CHIME RED II Tesla coil controller
- [third-light](https://github.com/anarkiwi/third-light) — Multiphysics SSTC/DRSSTC/QCW Tesla coil simulator with CUDA acceleration
#### Speech
- [pysigsaly](https://github.com/anarkiwi/pysigsaly) — Emulator of SIGSALY, Bell Labs' 1943 digital secure voice system
- [sp0256-al2-driver](https://github.com/anarkiwi/sp0256-al2-driver) — Serial driver for the SP0256A-AL2 speech chip, with a text to allophone converter

### Software defined networking
#### FAUCET
- [faucet](https://github.com/c65sdn/faucet) — OpenFlow 1.3 controller: layer 2 switching, VLANs, ACLs, IPv4 and IPv6 routing
- [c65of](https://github.com/c65sdn/c65of) — OpenFlow 1.3 protocol, packet parsing and controller library with no runtime dependencies
- [chewie](https://github.com/c65sdn/chewie) — Python 802.1X daemon
- [beka](https://github.com/c65sdn/beka) — Python BGP speaker
- [dovesnap](https://github.com/anarkiwi/dovesnap) — Docker network plugin for Open vSwitch
- [faucetconfrpc](https://github.com/anarkiwi/faucetconfrpc) — RPC server and client for FAUCET YAML config files
#### Tools
- [colatrl](https://github.com/colatrl/colatrl) — eBPF CLAT (464XLAT, RFC 6877) for Linux
- [tshark2pandas](https://github.com/anarkiwi/tshark2pandas) — tshark JSON packet dissections ingested directly into pandas

### Infrastructure and monitoring
- [lookout](https://github.com/anarkiwi/lookout) — Policy-controlled Docker Compose updates with a socket-free registry monitor, digest approvals, Cosign verification, health checks and automatic rollback.

### RF, SDR and radar
- [canny-valley](https://github.com/anarkiwi/canny-valley) — Linux control, signal processing and rail SAR imaging for the QM-RDK 2.4 GHz FMCW radar kit
- [sdrstream](https://github.com/anarkiwi/sdrstream) — SDR daemon streaming samples between RTL-SDR, bladeRF, USRP or SoapySDR devices and the network over gRPC
- [pic2iq](https://github.com/anarkiwi/pic2iq) — Image to I/Q sample converter whose spectrogram shows the image
- [grclyify](https://github.com/anarkiwi/grclyify) — CLI wrapper for generated GNU Radio flowgraphs: override variables and cap runtime
- [mbt](https://github.com/anarkiwi/mbt) — Arduino based LoRa water tank sensor.

### Video synthesis and FPGA
#### FPGA
- [reefervole](https://github.com/anarkiwi/reefervole) — LiteX development framework for the Colorlight 5A-75B FPGA board
- [c0neify](https://github.com/anarkiwi/c0neify) — DeMiSTify board target so MiST FPGA cores run on a Commodore One
#### Video
- [pyvmancer](https://github.com/anarkiwi/pyvmancer) — Python driver for the LZX Videomancer
- [syncsummoner](https://github.com/anarkiwi/syncsummoner) — Automated characterization and generative video processing for the LZX Videomancer
- [pyvidaesthetics](https://github.com/anarkiwi/pyvidaesthetics) — Perceptual video and audio metrics, flash analysis and novelty detection
- [pyvidcapturectl](https://github.com/anarkiwi/pyvidcapturectl) — Multi-source video capture sessions, timelines and replay
- [pyavermedia](https://github.com/anarkiwi/pyavermedia) — Linux GC553G2 controls and frame-accounted V4L2 recording
- [pyatemctl](https://github.com/anarkiwi/pyatemctl) — Blackmagic ATEM Mini Pro ISO control over USB and Ethernet on Linux
- [monogreen](https://github.com/anarkiwi/monogreen) — Monogreen: an 80x25 green character-screen visual instrument for the LZX Videomancer
- [rutt-etra-cv2](https://github.com/anarkiwi/rutt-etra-cv2) — Rutt/Etra scan processor as an OpenCV filter
- [nbtvencoder](https://github.com/anarkiwi/nbtvencoder) — Software televisor: NBTV (narrow-bandwidth television) encoder and decoder to WAV
- [pyiglasses](https://github.com/anarkiwi/pyiglasses) — 3D video encoder and head tracker driver for the 1995 Virtual i-O i-glasses
#### Vectrex
- [vekterm](https://github.com/anarkiwi/vekterm) — Baremetal PiTrex receiver drawing USB-DVG/vecterm vectors on a real Vectrex
- [pyvterm](https://github.com/anarkiwi/pyvterm) — Python driver for a PiTrex/Vectrex over serial, via the USB-DVG/vecterm protocol

### Agentic software engineering
#### Agent containers and guards
- [agent-guards](https://github.com/anarkiwi/agent-guards) — Shared hooks, directives and tools for containerized coding agents
- [claude](https://github.com/anarkiwi/claude) — Containerized Claude Code with agent-guards hooks
- [chatgpt](https://github.com/anarkiwi/chatgpt) — Containerized Codex CLI with agent-guards hooks
- [openagent](https://github.com/anarkiwi/openagent) — Containerized opencode on a local Ollama server, with agent-guards hooks
#### Code quality
- [pysayme](https://github.com/anarkiwi/pysayme) — Finder of project code that duplicates what installed dependencies already export
- [pyteastrainer](https://github.com/anarkiwi/pyteastrainer) — pytest plugin that fails runs whose tests add no coverage, are too slow or should be parametrized
- [pyfixturecache](https://github.com/anarkiwi/pyfixturecache) — SHA-256 pinned test fixtures resolved from local checkouts, HTTP mirrors and archives
- [virtuous-cycles](https://github.com/anarkiwi/virtuous-cycles) — Code metric budgets that can only get stricter
#### Experiment and compute management
- [stoneburner](https://github.com/anarkiwi/stoneburner) — Experiment ledger that keeps agents improving algorithms across sessions and conflicting metrics
- [stoneburner-mlir](https://github.com/anarkiwi/stoneburner-mlir) — Search MLIR pass pipelines with project-specific correctness checks and paired Stoneburner measurements.
- [llvm-irbridge](https://github.com/anarkiwi/llvm-irbridge) — Read, transform and verify MLIR and run matched LLVM toolchains
- [gateburner](https://github.com/anarkiwi/gateburner) — Bounded pipelines with CPU pools, optional CUDA and shared arrays, so agents use every core
- [forward-fashion](https://github.com/anarkiwi/forward-fashion) — CUDA Graph auditor: dead results, repeated operations, redundant waits and fusion opportunities

### Archived projects
- [desidulate](https://github.com/anarkiwi/desidulate) — Tools for analyzing C64 SID music
- [pipette](https://github.com/anarkiwi/pipette) — An SDN/NFV coprocessor controller.
- [notnicetcp](https://github.com/anarkiwi/notnicetcp) — Make TCP worse
- [confused](https://github.com/anarkiwi/confused) — A FUSE based filesystem confuser.
- [gamutRF](https://github.com/IQTLabs/gamutRF) — An SDR orchestrated scanner and collector.
- [samples2djidroneid](https://github.com/anarkiwi/samples2djidroneid) — DJI DroneID decoder from I/Q samples
- [mt_rx_samples_to_file](https://github.com/anarkiwi/mt_rx_samples_to_file) — enhanced UHD rx_samples_to_file
<!-- research-areas:end -->
