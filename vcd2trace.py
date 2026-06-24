#!/usr/bin/env python3

import io
import argparse
from collections import defaultdict
import numpy as np


def vcd_to_data(filename, only_regs=True):
    values = defaultdict(int)
    data = []
    regs = []

    def read_data(s, only_regs=True):
        res = 0

        if 'x' in s:
            return 0

        if s[0] == "b":
            s = s.split()
            v = int(s[0][1:], 2)
            name = s[1]

        else:
            v = int(s[0], 2)
            name = s[1:-2] #exclude newline

        if only_regs and name not in regs:
            return 0

        if name in values:
            res += "{0:b}".format(values[name] ^ v).count('1')


        values[name] = v

        return res

    with io.open(filename, 'r') as f:
        lines = f.readlines()
        # Collect registers
        if only_regs:
            for line in lines:
                if '$var reg ' in line:
                    s = line.split(' ')
                    if s[3] not in regs:
                        regs.append(s[3])
        hd = 0
        idx = 0
        for line in lines:
            if line == "$dumpvars\n":
                idx = lines.index(line)
                break

        for line in lines[idx + 1:-1]:
            if line == "$end\n":
                idx = lines.index(line, idx)
                break

        for line in lines[idx + 1:-1]:
            if line[0] == "#":
                data.append(hd)
                hd = 0
            else:
                hd += read_data(line, only_regs)

        data.append(hd)

    # Filter neg edge clk signal and tb assignments.
    data = np.asarray(data)
    r = range(0, len(data), 2)
    data = np.delete(data, r)

    return data

if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Convert VCD to simulated power trace using Hamming distance."
    )

    parser.add_argument(
        "filename",
        help="Input file name (VCD)."
    )

    args = parser.parse_args()

    print(vcd_to_data(args.filename))

