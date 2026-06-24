# VCD to simulate power trace

Call `make` to run the example.

## Limitations:

- All reg entries in the VCD file are treated as flip-flops. This might not correspond to actual flip-flops derived in hardware from the Verilog code.
- For each signal switch, the Hamming distance to the previous value is computed and accumulated - there is a power 'cost' of one per changed bit.
