---
subject: "Digital Electronics"
topic: 16
status: complete
tags:
  - ec
  - digital-electronics
---

[[INDEX|← Syllabus]] | [[15-Designing-A-CPU|← Previous]] | [[17-Advanced-Microarchitecture|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 16. Integrating Memory, Peripherals, and Software

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Integrating Memory Peripherals and Software))
    System-on-Chip Assembly
      SoC Architecture Components
      Memory-Mapped vs Port-Mapped IO
      Bus Protocols AXI AHB APB Wishbone
      Address Decoder and Interconnect
    Peripherals
      GPIO General-Purpose IO
      Timers Counters and PWM
      UART Asynchronous Serial
      SPI and I2C Synchronous Serial
      Interrupt Controller PLIC NVIC
      Direct Memory Access DMA
    Booting and Running Software
      Boot ROM and Startup Code
      Cross-Compilation Toolchain
      Memory Initialization .bss and .data
      On-Chip Debugging JTAG SWD
```

## 16.1 System-on-Chip Assembly

A standalone CPU core cannot interact with the physical world or execute persistent applications until it is integrated with memory subsystems, system buses, clock/reset managers, and I/O peripherals onto a unified **System-on-Chip (SoC)** or embedded microcontroller platform.

### 16.1.1 Components

A complete embedded SoC integrates five major functional subsystems around an on-chip interconnect fabric:

1. **Compute Subsystem:** One or more processor cores (e.g., RISC-V or ARM Cortex-M/A), tightly coupled instruction/data caches or Scratchpad SRAMs, and a hardware **Interrupt Controller**.
2. **Memory Subsystem:** Non-volatile **Boot ROM / Flash** (storing reset vectors and firmware) and volatile **On-Chip SRAM / External DRAM Controller**.
3. **System Interconnect:** High-bandwidth **Crossbar / Bus Matrix** for CPU-to-memory traffic bridged to a low-power **Peripheral Bus** for slow I/O registers.
4. **Infrastructure & Clocking:** On-chip PLLs, clock dividers/gating controllers, power-on reset (`POR`) synchronizers, and watchdog timers.
5. **Peripheral Subsystem:** Parallel digital I/O (`GPIO`), timers/PWM, serial communication engines (`UART`, `SPI`, `I2C`, `CAN`, `USB`), analog converters (`ADC`/`DAC`), and a **DMA Controller**.

![Figure 16.1](./assets/Figure-16.1.png)
> *Figure 16.1: Top-level System-on-Chip (SoC) block diagram showing the CPU core, Instruction/Data caches, DMA controller, High-Speed System Crossbar (AXI/AHB), Peripheral Bridge, and Memory-Mapped Peripherals (Boot ROM, SRAM, GPIO, Timer/PWM, UART, SPI, I2C, and Interrupt Controller).*

### 16.1.2 I/O addressing

Processors communicate with peripheral control, status, and data registers using one of two architectural addressing schemes:

| Dimension | Memory-Mapped I/O (MMIO) | Port-Mapped (Isolated) I/O (PMIO) |
| :--- | :--- | :--- |
| **Address Space** | Shares the **single unified memory address space** with RAM/ROM | Uses a **separate, dedicated I/O address space** (e.g., 16-bit `0x0000`–`0xFFFF`) |
| **Instructions Used** | Standard `LOAD` and `STORE` instructions (`lw`, `sw`) | Dedicated privileged instructions (`IN`, `OUT` in x86) |
| **Address Decoding** | Upper address bits decoded into Chip Selects for RAM vs. Peripherals | Separate control pin (`M/IO#`) distinguishes memory vs. I/O cycles |
| **Cache & Compiler Rule** | MMIO regions **must be marked uncacheable / strongly ordered** (`volatile` in C) | Inherently uncached; requires special intrinsics or assembly |
| **Architectures** | **RISC-V, ARM, MIPS** (universal in modern SoCs) | Legacy x86 (alongside modern MMIO / PCIe BARs) |

### 16.1.3 Bus protocols

On-chip interconnects standardize master-slave handshaking so IP blocks from different vendors integrate cleanly:

```mermaid
flowchart LR
    A["CPU Core and DMA Masters"] --> B["High-Speed Crossbar AXI4 or AHB"]
    B --> C["Main SRAM and Flash Controller"]
    B --> D["AXI-to-APB Bus Bridge"]
    D --> E["Low-Power Peripheral Bus APB"]
    E --> F["UART SPI I2C GPIO Timers"]
```

* **AMBA APB (Advanced Peripheral Bus):** Simple, low-power, non-pipelined two-phase bus (`SETUP` cycle followed by `ACCESS` cycle with `PSEL`, `PENABLE`, `PWRITE`, `PREADY`) ideal for slow peripheral registers.
* **AMBA AHB (Advanced High-Performance Bus) & Wishbone:** Single-clock-edge pipelined shared buses supporting burst transfers, split/retry responses, and multi-master arbitration.
* **AMBA AXI4 (Advanced eXtensible Interface):** High-throughput point-to-point interconnect splitting transactions into **five independent decoupled channels**—**Read Address (`AR`)**, **Read Data (`R`)**, **Write Address (`AW`)**, **Write Data (`W`)**, and **Write Response (`B`)**—each governed by two-way `VALID`/`READY` handshaking, out-of-order transaction IDs, and unaligned burst support.

### 16.1.4 Address decoder and interconnect

The **Interconnect Address Decoder** inspects the master's target address `ADDR[31:0]` against the SoC **Memory Map**, asserts the corresponding slave select (`PSEL_k` / `HSEL_k`), and routes the selected slave's `RDATA` and `READY` back to the initiating master via a read-data multiplexer. Decoding an unmapped address triggers a hardware **Bus Fault / Access Fault** exception so the CPU never hangs waiting indefinitely for `READY`.

---

## 16.2 Peripherals

### 16.2.1 GPIO

A **General-Purpose Input/Output (GPIO)** peripheral exposes software-configurable digital pins to external circuitry. Each GPIO bank is controlled via memory-mapped registers:

* **Direction Register (`DIR` / `MODER`):** Configures each pin individually as an **Input** (tri-stating the output driver) or **Output**.
* **Output Data Register (`ODR`) & Atomic Set/Clear Registers (`BSRR`):** Drives logic `1` or `0` onto output pins; dedicated `SET` and `CLEAR` write-only registers allow atomic single-pin toggling in one store instruction without read-modify-write race conditions across interrupts.
* **Input Data Register (`IDR`):** Samples external pin voltages synchronized through a **2-FF synchronizer** (Section 9.2.3) to prevent metastability.
* **Pull-Up / Pull-Down & Drive Configuration:** Selects internal weak pull resistors, open-drain vs. push-pull output stage, slew rate, and **Alternate Function (`AF`)** muxing (connecting the physical pad to `UART_TX`, `SPI_SCK`, or `PWM_OUT`).

![Figure 16.2](./assets/Figure-16.2.png)
> *Figure 16.2: Internal hardware structure of a single bidirectional GPIO pad cell showing the output push-pull/open-drain driver, tri-state direction enable, programmable pull-up/pull-down resistors, Schmitt-trigger input buffer, 2-FF input synchronizer, and alternate-function multiplexers.*

### 16.2.2 Timers/counters and PWM

Hardware **Timers/Counters** free the CPU from software delay loops by counting divided system clock ticks in a dedicated $16$- or $32$-bit counter register (`CNT`):

* **Prescaler (`PSC`):** A programmable clock divider dividing $f_{\text{sys}}$ by $(\text{PSC} + 1)$ to set the timer tick resolution.
* **Auto-Reload Register (`ARR`):** Defines the period ceiling; when `CNT == ARR`, `CNT` resets to `0` and asserts a periodic timer overflow interrupt (`UIF`).
* **Input Capture:** Latches the instantaneous `CNT` value into a Capture/Compare Register (`CCR`) upon an external rising/falling edge to measure pulse widths or signal frequencies with hardware cycle precision.
* **Pulse-Width Modulation (PWM):** Continuously compares `CNT` against `CCR` to drive an output pin HIGH while `CNT < CCR` and LOW while `CNT >= CCR`, generating a square wave of frequency $f_{\text{PWM}}$ and programmable duty cycle $D$:

$$
f_{\text{PWM}} = \frac{f_{\text{sys}}}{(\text{PSC} + 1)(\text{ARR} + 1)}, \qquad D = \frac{\text{CCR}}{\text{ARR} + 1}
$$

### 16.2.3 UART

A **Universal Asynchronous Receiver/Transmitter (UART)** performs full-duplex asynchronous serial communication over two dedicated lines (`TX` and `RX`) **without a shared clock wire**:

* **Frame Structure:** Idle line held HIGH (`1`), followed by **1 Start Bit** (`0`), **5 to 8 Data Bits** (transmitted LSB-first), an optional **Parity Bit**, and **1 or 2 Stop Bits** (`1`).
* **Baud Rate Synchronization:** Transmitter and receiver agree beforehand on a nominal **baud rate** (bits per second, e.g., $9600$ or $115{,}200\text{ bps}$). The receiver oversamples `RX` at $16\times$ the baud rate (`Baud16` tick), detects the Start Bit falling edge, counts $8$ oversample ticks to locate the **exact center of the Start Bit**, and then samples every subsequent data bit at $16$-tick intervals (tolerating up to $\pm 4\%$ clock frequency mismatch between sender and receiver).

![Figure 16.3](./assets/Figure-16.3.png)
> *Figure 16.3: Standard 8-N-1 UART asynchronous serial frame waveform showing idle HIGH state, Start bit (`0`), 8 LSB-first data bits (`D0`–`D7`), Stop bit (`1`), and receiver 16x oversampling mid-bit sampling points.*

### 16.2.4 SPI and I2C

| Feature | SPI (Serial Peripheral Interface) | $\text{I}^2\text{C}$ (Inter-Integrated Circuit) |
| :--- | :--- | :--- |
| **Signal Wires** | $4$ wires: `SCLK`, `MOSI`, `MISO`, plus one active-low Chip Select ($\overline{\text{CS}_k}$) per slave | $2$ open-drain wires with pull-up resistors: `SCL` (clock) and `SDA` (bidirectional data) |
| **Duplex Mode** | **Full-duplex** simultaneous transmit and receive | **Half-duplex** bidirectional time-multiplexed transfers |
| **Slave Addressing** | Hardware **dedicated $\overline{\text{CS}}$ pin** per slave device | Software **7-bit or 10-bit device address** transmitted in first byte after `START` condition |
| **Clock & Polarity Modes** | $4$ modes defined by `CPOL` (clock idle polarity) and `CPHA` (sampling edge phase) | Single standard edge rule (`SDA` stable while `SCL` is HIGH; transitions while `SCL` is LOW, except `START`/`STOP`) |
| **Flow Control & ACK** | None (master shifts blindly at fixed `SCLK`) | Bit-level **ACK/NACK** bit after every byte + slave **clock stretching** (holding `SCL` LOW) |
| **Typical Speed** | $10\text{ MHz}\text{--}100+\text{ MHz}$ (Flash, displays, high-speed ADCs) | $100\text{ kHz}$ (Standard), $400\text{ kHz}$ (Fast), $1\text{ MHz}$ (Fast-Mode Plus) (sensors, EEPROMs, PMICs) |

### 16.2.5 Interrupt controller

Polling peripheral status flags in a loop wastes CPU cycles and adds unpredictable response latency. A hardware **Interrupt Controller** (such as ARM **NVIC** or RISC-V **PLIC**) aggregates asynchronous interrupt request (`IRQ`) lines from all peripherals:

1. **Masking & Pending:** Masks disabled IRQs (`IE` register) and latches incoming edge/level requests into `Pending` bits.
2. **Priority Arbitration:** Selects the highest-priority pending IRQ exceeding the CPU's current priority threshold and asserts a single `EXT_INT` signal to the CPU core.
3. **Vectored Dispatch & Context Save:** The CPU finishes the current instruction, saves `PC` and status flags onto the stack (or `mepc`/`mstatus` CSRs), fetches the Interrupt Service Routine (**ISR**) handler address from the **Interrupt Vector Table**, executes the ISR, and executes a return-from-interrupt instruction (`mret` / `bx lr`) to resume interrupted execution seamlessly.

### 16.2.6 DMA

A **Direct Memory Access (DMA) Controller** is a specialized bus-master data-transfer engine that moves large blocks of data directly between peripherals and memory (or memory-to-memory) **without CPU intervention**:

1. The CPU configures the DMA channel's memory-mapped registers (`SRC_ADDR`, `DST_ADDR`, `TRANSFER_COUNT`, burst width, address increment mode) and sets `ENABLE = 1`.
2. When a peripheral asserts its `DMA_REQ` line (e.g., ADC conversion complete or UART RX FIFO non-empty), the DMA arbitrates for the system bus, reads from `SRC_ADDR`, writes to `DST_ADDR`, increments pointers, and decrements `TRANSFER_COUNT`.
3. Only when the entire block transfer completes (`TRANSFER_COUNT == 0`) does the DMA assert a single completion interrupt to the CPU—eliminating thousands of per-byte CPU interrupts.

---

## 16.3 Booting and Running Software

### 16.3.1 Boot ROM and startup code

When power is applied and global reset de-asserts, the CPU `PC` initializes to a hardwired **Reset Vector** address pointing into immutable on-chip **Boot ROM**:

1. **Boot ROM Execution:** Initializes critical clocks/watchdogs, samples boot-mode strapping pins (`BOOT[1:0]`), optionally verifies cryptographic firmware signatures (**Secure Boot**), and jumps to the application entry point in Flash/RAM (or loads an image over UART/SPI/SD/USB).
2. **Startup Code (`crt0` — C Runtime Zero):** Executes assembly initialization before calling C `main()`:
   * Initializes the **Stack Pointer (`SP`)** to the top of RAM.
   * Sets up the Interrupt Vector Table base register (`mtvec` / `VTOR`).
   * Copies initialized global variables from Flash to RAM and zeroes uninitialized variables, then branches to `main()`.

### 16.3.2 Toolchain

Translating high-level C/C++ source files into a memory-mapped binary image for an embedded target uses a **cross-compilation toolchain**:

```mermaid
flowchart LR
    A["C and Assembly Source .c .s"] --> B["Compiler and Assembler gcc as"]
    B --> C["Relocatable Object Files .o"]
    C --> D["Linker ld plus Linker Script .ld"]
    D --> E["Executable ELF Image .elf"]
    E --> F["Objcopy Binary or Intel HEX .bin .hex"]
```

* **Compiler (`gcc` / `clang`):** Compiles C source into target ISA assembly code.
* **Assembler (`as`):** Translates assembly instructions into machine-code object files (`.o`) with unresolved symbol references.
* **Linker (`ld`) & Linker Script (`.ld`):** Combines all `.o` files and libraries, resolves external symbol addresses, and places code/data sections into physical memory regions defined by the `.ld` memory map (`FLASH` for read-only `.text`/`.rodata`, `SRAM` for `.data`/`.bss`/stack/heap).

### 16.3.3 Memory initialization

A compiled executable image partitions program memory into four standard sections:

| Section | Contents | Stored in Non-Volatile Flash? | Resides in Volatile RAM at Runtime? | Startup Action in `crt0` |
| :--- | :--- | :--- | :--- | :--- |
| **`.text`** | Executable machine instructions | Yes | Optional (executed directly from Flash via XIP) | None (unless copied to fast ITCM SRAM) |
| **`.rodata`** | Read-only constants (`const` tables, string literals) | Yes | Optional | None |
| **`.data`** | Initialized non-zero global & static variables (`int x = 42;`) | Yes (Load Memory Address, **LMA**) | Yes (Virtual Memory Address, **VMA**) | **Copied** byte-for-byte from Flash LMA to RAM VMA |
| **`.bss`** | Uninitialized (zero-initialized) global & static variables (`int buf[256];`) | **No** (saves Flash space; only start/end symbols stored) | Yes | **Zero-filled** across `[__bss_start, __bss_end)` in RAM |

### 16.3.4 Debugging

Because embedded SoCs lack desktop monitors and keyboards, processors integrate a hardware **On-Chip Debug (OCD) Module** accessed externally via **JTAG** (IEEE 1149.1, 4–5 pins: `TCK`, `TMS`, `TDI`, `TDO`, `TRST#`) or **SWD** (ARM Serial Wire Debug, 2 pins: `SWCLK`, `SWDIO`):

* **Halt-Mode Debugging:** Halts the CPU clock or enters Debug Mode, allowing a host debugger (`GDB` + `OpenOCD`) to read/write any GPR, CSR, or memory-mapped peripheral register and single-step instructions.
* **Hardware Breakpoints & Watchpoints:** Comparators match `PC` against target instruction addresses (essential when debugging code executing out of read-only Flash where software `EBREAK` instructions cannot be patched in) or match data load/store addresses to trap memory corruption.

---

![Figure 16.4](./assets/Figure-16.4.png)
> *Figure 16.4: Embedded system boot sequence from reset vector in Boot ROM through C runtime startup to main application execution in SRAM.*


[[INDEX|← Syllabus]] | [[15-Designing-A-CPU|← Previous]] | [[17-Advanced-Microarchitecture|Next →]] | [[CHEATSHEET|Cheat Sheet]]
