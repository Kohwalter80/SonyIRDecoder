\# Sony IR Decoder (SIRC) for Saleae Logic 2



A High Level Analyzer (HLA) for the Sony Infrared (SIRC) protocol extension for Saleae Logic 2 software.



This extension automatically detects and decodes \*\*12-bit, 15-bit, and 20-bit\*\* SIRC commands. It utilizes pulse width measurement to accurately decode signals regardless of the gap between packets.



\## Key Features



\* \*\*Auto-Detection:\*\* Automatically identifies and decodes SIRC-12, SIRC-15, and SIRC-20 protocols without manual configuration.

\* \*\*Dual-Format RAW Values:\*\* Displays hexadecimal values in both:

&nbsp;   \* \*\*LSB First:\*\* The standard Sony format.

&nbsp;   \* \*\*MSB First:\*\* Useful for comparison with raw stream buffers or specific libraries.

\* \*\*Detailed Decoding:\*\* Visualizes the Command (7-bit), Address (5/8/13-bit), and Bit Count.

\* \*\*Robust Timing:\*\* Uses pulse width logic (Dual Edge) instead of simple clock edges, making it resilient to irregular packet intervals.



\## Installation



1\.  Download or clone this repository to your computer.

2\.  Open \*\*Saleae Logic 2\*\*.

3\.  Click on the \*\*Extensions\*\* icon (right sidebar).

4\.  Click on the \*\*...\*\* (menu) or \*\*Load Existing Extension\*\*.

5\.  Select the `extension.json` file located in this repository folder.



\## ⚠️ Required Configuration (Crucial Step)



To measure the pulse width correctly (Active Low), this analyzer requires input from both the rising and falling edges of the signal. You must set up a \*\*Simple Parallel\*\* analyzer as the input source with the following specific settings:



1\.  Add a \*\*Simple Parallel\*\* analyzer in Logic 2.

2\.  \*\*Data:\*\* Select your IR Receiver channel (e.g., \*Channel 0\*).

3\.  \*\*Clock:\*\* Select the \*\*SAME\*\* channel (e.g., \*Channel 0\*).

4\.  \*\*Clock Edge:\*\* Set to \*\*Both Edges\*\* (This is mandatory).



\### Adding the Sony Decoder

1\.  After setting up the Simple Parallel analyzer, add the \*\*Sony IR Decoder (SIRC)\*\* analyzer.

2\.  \*\*Input Analyzer:\*\* Select the \*Simple Parallel\* instance you just created.



\## How it Works



Unlike standard decoders that might rely on the distance between clock edges, this analyzer measures the duration of the "Low" state (Active) and "High" state (Idle):



\* \*\*Start Bit:\*\* ~2.4ms Low

\* \*\*Bit 1:\*\* ~1.2ms Low

\* \*\*Bit 0:\*\* ~0.6ms Low



By using the "Both Edges" setting on the Simple Parallel input, the Python script receives an event for every state change, allowing for precise calculation of these durations.



\## Output Example



The analyzer generates a bubble over the signal containing:

`CMD: 21 | ADDR: 1 | Bits: 12 | LSB: 0xA95 | MSB: 0xA95`



\## Author



\*\*Daniel Kohwalter Catarino\*\*



\## License



This project is licensed under the MIT License - see the LICENSE file for details.

