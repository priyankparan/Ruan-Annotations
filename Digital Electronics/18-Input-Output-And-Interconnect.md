---
subject: "Digital Electronics"
topic: 18
status: figures-pending
tags:
  - ec
  - digital-electronics
---

[[INDEX|← Syllabus]] | [[17-Advanced-Microarchitecture|← Previous]] | [[19-Implementation-Verification-And-Test|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 18. Input/Output and Interconnect

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Input Output and Interconnect))
    I O Organization
      Programmed I O Polling
      Interrupt-Driven I O
      Interrupt Priority Schemes
      Direct Memory Access DMA
      I O Processors and Channels
      Asynchronous Handshaking
    Serial and Parallel Interfaces
      Asynchronous Serial UART RS-232
      Synchronous Serial SPI I2C I2S
      Differential and High-Speed PCIe USB LVDS
      Parallel Buses PCI ISA
    Analog Interfaces
      Digital-to-Analog Converters DAC
      Analog-to-Digital Converters ADC
      Signal Conditioning and Anti-Aliasing
    I O Interface and Transfer Modes
      Peripheral Interface Chips 8255 8259
      Strobe vs Handshaking Transfers
      Modes of Data Transfer
      Bus Arbitration Schemes
```

## 18.1 I/O Organization

Input/Output (I/O) subsystems bridge the massive speed, voltage, and protocol gap between nanosecond-scale CPU cores and millisecond-to-microsecond electromechanical or human-interface peripherals.

### 18.1.1 Programmed I/O

In **Programmed I/O (PIO / Polling)**, the CPU executes an explicit software loop that repeatedly reads a peripheral's memory-mapped **Status Register** until a `READY` (or `BUSY == 0`) flag asserts, and then executes a `LOAD` or `STORE` instruction to transfer a single data word:
* **Advantages:** Minimal hardware complexity; deterministic latency when the CPU has no other tasks.
* **Disadvantages:** Wastes $100\%$ of CPU execution cycles in busy-wait spin loops while slow peripherals complete operations.

### 18.1.2 Interrupt-driven I/O

**Interrupt-Driven I/O** eliminates busy-waiting by allowing the CPU to execute productive foreground tasks while a peripheral performs its operation; when ready, the peripheral asserts an **Interrupt Request (`IRQ`)** signal:
1. The CPU finishes the current instruction, saves architectural context (`PC` and `PSW`), disables nested lower-priority interrupts, and jumps to the **Interrupt Service Routine (ISR)**.
2. The ISR reads/writes the peripheral data register (clearing the pending interrupt flag) and executes a return-from-interrupt instruction (`mret` / `iret`).
* **Limitation:** While ideal for low-rate events (keyboards, UART bytes, timer ticks), high-throughput devices (Gigabit Ethernet, NVMe SSDs) would overwhelm the CPU with ISR context-switch overhead if every word triggered an interrupt.

### 18.1.3 Priority schemes

When multiple peripherals assert interrupt requests simultaneously, a **Priority Interrupt Controller** determines service order:
* **Software Polling Chain:** ISR queries peripheral status registers sequentially from highest to lowest priority; simple hardware, slow worst-case response.
* **Hardware Daisy-Chain (Serial Priority):** A single `Interrupt Acknowledge (INTA)` line threads serially from the highest-priority device (`Device 0`) to the lowest (`Device N`). If `Device k` has a pending IRQ, it blocks `INTA` from propagating further and places its **Interrupt Vector Address** onto the data bus.
* **Parallel Priority Encoder (e.g., Intel 8259 / ARM NVIC):** All `IRQ` lines feed a hardware priority encoder with an **Interrupt Mask Register (`IMR`)** and **In-Service Register (`ISR`)**, dispatching the highest-priority unmasked vector in a single clock cycle.

### 18.1.4 DMA

**Direct Memory Access (DMA)** delegates bulk block transfers directly to a dedicated **DMA Controller (DMAC)** bus master, completely bypassing CPU registers:

![Figure 18.1](./assets/Figure-18.1.png)
> *Figure 18.1: Direct Memory Access (DMA) system architecture illustrating `DMA_REQ`/`DMA_ACK` peripheral handshaking, `HOLD`/`HLDA` bus mastership transfer with the CPU, and direct peripheral-to-memory data transfers.*

1. **Initialization:** CPU writes `Starting Address`, `Word Count`, and `Direction (Read/Write)` into the DMA's internal registers.
2. **Bus Acquisition:** When the peripheral asserts `DMA_REQ`, the DMAC asserts `BUS_REQ (HOLD)` to the CPU; the CPU finishes its current bus cycle, tri-states its address/data/control pins, and asserts `BUS_GRANT (HLDA)`.
3. **Transfer Modes:**
   * **Burst Mode:** DMAC retains the bus until the entire block of $N$ words is transferred (maximum throughput, longest CPU bus stall).
   * **Cycle Stealing:** DMAC transfers **one word per bus request** and immediately releases the bus back to the CPU, interleaving DMA transfers with CPU execution.
   * **Transparent Mode:** DMAC transfers data *only* during clock cycles when the CPU is executing internal register/ALU operations and not using the external memory bus.

### 18.1.5 I/O processors/channels

In mainframe and enterprise server architectures, an **I/O Processor (IOP / Channel Processor)** extends DMA into a specialized auxiliary processor with its own instruction set (**Channel Command Words, CCWs**) stored in main memory. The main CPU initiates an entire complex I/O program (e.g., scatter-gather disk transfers, error retries, format conversions) with a single `START I/O` instruction, and the IOP executes the CCW program independently before interrupting the CPU upon completion.

### 18.1.6 Handshaking

Because peripheral clocks and response times are often asynchronous to the system bus, **interlocked handshaking** guarantees reliable data transfer regardless of sender or receiver speed:
* **Source-Initiated Handshake:** Source places `DATA` on bus $\to$ asserts `DATA_VALID` $\to$ Destination latches `DATA` and asserts `DATA_ACCEPTED` $\to$ Source drops `DATA_VALID` $\to$ Destination drops `DATA_ACCEPTED`.
* **Destination-Initiated Handshake:** Destination asserts `READY_FOR_DATA` $\to$ Source places `DATA` and asserts `DATA_VALID` $\to$ Destination latches `DATA` and drops `READY_FOR_DATA` $\to$ Source drops `DATA_VALID`.

---

## 18.2 Serial and Parallel Interfaces

### 18.2.1 Asynchronous serial (UART/RS-232)

* **UART Framing:** Transmits characters framed by a `START` bit (`0`), $7\text{--}8$ LSB-first data bits, optional parity, and $1\text{--}2$ `STOP` bits (`1`) at a mutually configured baud rate (Section 16.2.3).
* **RS-232 Physical Layer:** Uses single-ended bipolar voltage levels for high noise immunity over cables up to $15\text{ m}$:
  * **Mark (Logic `1` / Idle):** $-3\text{ V}$ to $-15\text{ V}$ (typically $-12\text{ V}$).
  * **Space (Logic `0` / Start):** $+3\text{ V}$ to $+15\text{ V}$ (typically $+12\text{ V}$).
  * Level-shifting transceiver ICs (such as the `MAX232` using internal charge pumps) translate between $3.3\text{ V}/5\text{ V}$ CMOS UART pins and bipolar RS-232 lines.

### 18.2.2 Synchronous serial

Synchronous serial protocols transmit a shared clock signal alongside data (or embed it), achieving much higher data rates than UART:
* **SPI (4-Wire Full-Duplex):** `SCLK`, `MOSI`, `MISO`, $\overline{\text{CS}}$; simple shift-register hardware, speeds up to $100+\text{ MHz}$.
* **$\text{I}^2\text{C}$ (2-Wire Multi-Master Open-Drain):** `SCL` and `SDA` with 7/10-bit addressing, bit-level `ACK/NACK`, and clock stretching.
* **$\text{I}^2\text{S}$ (Inter-IC Sound):** Dedicated 3-wire synchronous serial audio bus (`BCLK` bit clock, `LRCLK` word-select left/right channel clock, and `SDATA` PCM audio stream).

### 18.2.3 Differential and high-speed

At multi-hundred megabit to multi-gigabit speeds ($1\text{ Gbps}\text{--}64+\text{ Gbps}$), single-ended signals fail due to ground bounce, electromagnetic radiation (EMI), and clock-to-data skew. High-speed serial links (**SerDes — Serializer/Deserializer**) use three key techniques:
1. **Differential Signaling (`D+` and `D-`):** Transmits complementary currents/voltages over a tightly coupled twisted-pair or controlled-impedance PCB differential pair ($Z_{\text{diff}} = 90\text{ }\Omega$ or $100\text{ }\Omega$). External electromagnetic interference couples equally onto both wires (**common-mode noise**) and is rejected by the differential receiver ($V_{\text{diff}} = V_+ - V_-$).
2. **Embedded Clocking & CDR:** Eliminates separate clock wires (and clock-to-data skew) by encoding the clock directly into the serial data stream via line coding (**8b/10b**, **64b/66b**, **128b/130b**, or **PAM4** signaling) and recovering it at the receiver using a **Clock and Data Recovery (CDR)** PLL.
3. **Standard High-Speed Interfaces:**
   * **LVDS (Low-Voltage Differential Signaling):** $\pm 350\text{ mV}$ current-mode swing across a $100\text{ }\Omega$ termination resistor; ultra-low power and EMI.
   * **USB (Universal Serial Bus):** Differential half-duplex (`USB 2.0` NRZI bit-stuffing) or dual-simplex full-duplex (`USB 3.x / USB4`) packetized host-polled serial bus.
   * **PCIe (Peripheral Component Interconnect Express):** Point-to-point layered packet protocol using $1$ to $16$ independent bidirectional differential **lanes** (`x1`, `x4`, `x8`, `x16`), scaling from $2.5\text{ GT/s}$ (Gen 1) to $64\text{ GT/s}$ (Gen 6 PAM4).

### 18.2.4 Parallel buses

Classical **parallel buses** (such as legacy `ISA`, `PCI`, `IDE/PATA`, and `IEEE-1284` Centronics) transmit $8, 16, 32$, or $64$ bits simultaneously across parallel wires alongside shared address and strobe lines. While simple at low frequencies ($< 66\text{ MHz}$), parallel buses hit a fundamental **bit-to-bit skew wall** at high frequencies: tiny differences in PCB trace length cause bits of the same word to arrive at different times, which is why modern interconnects replaced wide parallel buses with narrow, multi-gigabit **differential serial lanes**.

---


![Figure 18.4](./assets/Figure-18.4.png)
> *Figure 18.4: Timing waveforms comparing asynchronous UART framing, synchronous SPI (MOSI/MISO/SCLK/CS), and open-drain I2C (SDA/SCL) protocols.*

## 18.3 Analog Interfaces

Real-world sensors (microphones, accelerometers, thermocouples, cameras) and actuators (speakers, motors, RF transmitters) operate in the continuous analog domain, requiring **Digital-to-Analog Converters (DACs)** and **Analog-to-Digital Converters (ADCs)**.

### 18.3.1 DAC

An $N$-bit **DAC** converts an unsigned binary code $D = \sum_{i=0}^{N-1} b_i 2^i$ ($b_i \in \{0, 1\}$) into a proportional analog voltage or current relative to a precision reference $V_{\text{ref}}$:

$$
V_{\text{out}} = V_{\text{ref}} \sum_{i=0}^{N-1} b_i \, 2^{i - N} = V_{\text{LSB}} \cdot D, \qquad \text{where } V_{\text{LSB}} = \frac{V_{\text{ref}}}{2^N}
$$

![Figure 18.2](./assets/Figure-18.2.png)
> *Figure 18.2: Four-bit R-2R Ladder Digital-to-Analog Converter (DAC) schematic showing binary-weighted current division across the R-2R resistor network and an inverting op-amp current-to-voltage output stage.*

* **Binary-Weighted Resistor DAC:** Switches currents through resistors $R, 2R, 4R, \dots, 2^{N-1}R$ into a summing op-amp; impractical for $N > 8$ due to the huge $2^{N-1}:1$ resistor ratio spread.
* **R-2R Ladder DAC:** Uses **only two resistor values** ($R$ and $2R$) arranged in a repeating ladder network where every node divides current equally by $2$, guaranteeing precision matching on monolithic ICs.
* **Key DAC Metrics:** Resolution ($N$ bits), **Differential Non-Linearity (DNL)** (step-size deviation from $1\text{ LSB}$; $|\text{DNL}| < 1\text{ LSB}$ guarantees monotonicity), **Integral Non-Linearity (INL)** (cumulative deviation from ideal straight line), and **Settling Time**.

### 18.3.2 ADC

An $N$-bit **ADC** samples a continuous analog voltage $V_{\text{in}}(t)$ at discrete intervals $T_s = 1 / f_s$ (satisfying the **Nyquist-Shannon Sampling Theorem**, $f_s > 2 f_{\max}$) and quantizes each sample into an $N$-bit digital code $\lfloor V_{\text{in}} / V_{\text{LSB}} \rfloor$, introducing an inherent **quantization error** bounded by $\pm \frac{1}{2}\text{ LSB}$ and yielding a theoretical ideal Signal-to-Quantization-Noise Ratio:

$$
\text{SQNR}_{\text{ideal}} = 6.02 \, N + 1.76 \text{ dB}
$$

![Figure 18.3](./assets/Figure-18.3.png)
> *Figure 18.3: Block diagram of a Successive Approximation Register (SAR) ADC showing the Sample-and-Hold (S/H) circuit, analog comparator, internal N-bit DAC, and binary-search SAR control logic.*

| ADC Architecture | Operating Principle | Conversion Time | Resolution | Primary Application |
| :--- | :--- | :--- | :--- | :--- |
| **Flash (Parallel) ADC** | $2^N - 1$ parallel comparators + priority encoder | $1$ clock cycle (fastest, $\text{GSPS}$) | Low ($4\text{--}8$ bits; area $\propto 2^N$) | Radar, oscilloscopes, high-speed RF |
| **SAR (Successive Approximation)** | Binary search over $N$ cycles using $1$ comparator + $1$ internal DAC | $N$ clock cycles ($\text{MSPS}$) | Medium-High ($10\text{--}18$ bits) | General microcontroller peripherals, data acquisition |
| **Sigma-Delta ($\Sigma\Delta$) ADC** | $1$-bit oversampling modulator + noise shaping + digital decimation filter | Many oversampled cycles ($\text{kSPS}$) | Very High ($16\text{--}24+$ bits) | Precision audio, biomedical, industrial weigh scales |
| **Pipelined ADC** | Cascaded coarse-to-fine multi-bit stages with digital error correction | $1$ sample/cycle throughput (multi-cycle latency) | Medium ($10\text{--}16$ bits at $100+\text{ MSPS}$) | Wireless base stations, medical ultrasound, video |

### 18.3.3 Signal conditioning

Before an analog sensor signal reaches an ADC, **analog signal conditioning** ensures accurate, aliasing-free conversion:
1. **Amplification & Level Shifting:** Instrumentation amplifiers scale millivolt sensor signals to match the ADC's full-scale input range $[0, V_{\text{ref}}]$ while rejecting common-mode noise.
2. **Anti-Aliasing Low-Pass Filter:** Removes spectral components above the Nyquist frequency ($f_s / 2$) *prior* to sampling so high-frequency noise does not fold (**alias**) back into the baseband signal.
3. **Sample-and-Hold (S/H):** Captures the analog input onto a holding capacitor and keeps it strictly constant during the entire ADC conversion window.

---

## 18.4 I/O Interface and Transfer Modes

### 18.4.1 I/O interface units and peripheral interface chips

An **I/O Interface Unit** sits between the system bus and an external peripheral, containing an **Address Decoder**, **Data Bus Buffers**, **Command/Control Registers**, and **Status Registers**:
* **Programmable Peripheral Interface (e.g., Intel 8255 PPI):** Provides three software-configurable 8-bit parallel ports (`Port A`, `Port B`, `Port C`) supporting simple I/O (Mode 0), strobed handshaking I/O (Mode 1), and bidirectional strobed bus I/O (Mode 2).
* **Programmable Interval Timer (`8254`) & Interrupt Controller (`8259`):** Offload periodic event counting and multi-level interrupt prioritization from the CPU.

### 18.4.2 Asynchronous data transfer (strobe, handshaking)

When two units do not share a common synchronous clock, data transfers use either:
1. **Strobe Control (Open-Loop):** A single control pulse (`STROBE`) signals valid data. Simple, but risky because the transmitter has no confirmation that the receiver actually captured the data before removing it from the bus.
2. **Two-Wire Handshaking (Closed-Loop):** Uses complementary `DATA_VALID` and `DATA_ACCEPTED` signals (Section 18.1.6), guaranteeing safe transfer at the speed of the slower unit.

### 18.4.3 Modes of transfer

Summary comparison of the three fundamental CPU-to-I/O data transfer mechanisms:

```mermaid
flowchart LR
    A["Data Transfer Modes"] --> B["Programmed I O"]
    A --> C["Interrupt-Driven I O"]
    A --> D["Direct Memory Access DMA"]
    B --> B1["CPU Polls Status Continuously"]
    C --> C1["Peripheral Interrupts CPU Per Word"]
    D --> D1["DMA Transfers Block Interrupts Once"]
```

| Transfer Mode | Initiated By | Data Moved By | CPU Overhead | Best Suited For |
| :--- | :--- | :--- | :--- | :--- |
| **Programmed I/O** | CPU software loop | CPU instructions | Highest ($100\%$ busy-wait) | Ultra-simple low-cost systems, initial boot diagnostics |
| **Interrupt-Driven I/O** | Peripheral `IRQ` | CPU inside ISR | Moderate (ISR entry/exit per transfer) | Low-to-moderate rate asynchronous events (UART, keys, timers) |
| **Direct Memory Access (DMA)** | CPU setup, then Peripheral `DMA_REQ` | Dedicated DMA hardware | Lowest ($1$ interrupt per entire block) | High-speed bulk streams (ADC buffers, SPI flash, Ethernet, audio) |

### 18.4.4 Bus arbitration schemes

When multiple bus masters (CPU core, DMA controller, PCIe/USB host controllers) share a common system bus, a **Bus Arbiter** ensures at most one master drives the bus at any instant:
1. **Daisy-Chaining (Serial Arbitration):** Central arbiter asserts a single `Bus Grant (BG)` line routed serially through all masters in fixed physical priority order; the first requesting master intercepts `BG` and asserts `Bus Busy (BBSY)`. Simple wiring, but suffers from propagation delay along the chain and potential starvation of low-priority masters.
2. **Polling (Centralized Counter):** Arbiter cycles a binary counter across master addresses (`Poll[k-1:0]`); when the polled master has an active request, it asserts `BBSY` to halt the counter and claim the bus.
3. **Independent Requests with Centralized Arbiter:** Every master has a dedicated `(REQ_i, GNT_i)` wire pair connected to a central arbiter implementing **Fixed Priority**, **Round-Robin (Rotating Priority)**, or **Weighted Fair Queuing**, providing fast single-cycle arbitration and starvation-free fairness.

---


![Figure 18.5](./assets/Figure-18.5.png)
> *Figure 18.5: Comparison of programmed I/O (polling), interrupt-driven I/O, and Direct Memory Access (DMA) data-transfer paths between peripheral and memory.*

[[INDEX|← Syllabus]] | [[17-Advanced-Microarchitecture|← Previous]] | [[19-Implementation-Verification-And-Test|Next →]] | [[CHEATSHEET|Cheat Sheet]]
