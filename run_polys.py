#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# PYTHON_ARGCOMPLETE_OK
import os
import struct
import itertools
import unittest


polys = [
    [(1.0, 2.5), (3.5, 4.0), (2.5, 1.5)],
    [(7.0, 1.2), (5.1, 3.0), (0.5, 7.5), (0.8, 9.0)],
    [(3.4, 6.3), (1.2, 0.5), (4.6, 9.2)],
]


def make_header(polys):
    flattened = list(itertools.chain(*polys))
    min_x = min(x for x, _ in flattened)
    max_x = max(x for x, _ in flattened)
    min_y = min(y for _, y in flattened)
    max_y = max(y for _, y in flattened)
    file_code = 0x1234
    return file_code, min_x, max_x, min_y, max_y, len(polys)


def write_polys(filename: str, polys) -> None:
    # flattened = list(itertools.chain(*polys))
    # min_x = min(x for x, _ in flattened)
    # max_x = max(x for x, _ in flattened)
    # min_y = min(y for _, y in flattened)
    # max_y = max(y for _, y in flattened)
    # file_code = 0x1234
    file_code, min_x, max_x, min_y, max_y, len_polys = make_header(polys)

    with open(filename, "wb") as f:
        f.write(
            struct.pack("<iddddi", file_code, min_x, max_x, min_y, max_y, len(polys))
        )
        # for poly in polys:
        #     f.write(struct.pack("<i", len(poly)))
        #     for pt in poly:
        #         f.write(struct.pack("<dd", *pt))


def read_polys(filename: str):
    with open(filename, "rb") as f:
        header = f.read(40)
        file_code, min_x, max_x, min_y, max_y, len_polys = struct.unpack(
            "<iddddi", header
        )
        return file_code, min_x, max_x, min_y, max_y, len_polys
        # polys = []
        # for n in range(len_polys):
        #     poly = []
        #     size = struct.unpack("<i", f.read(struct.calcsize("<i")))
        #     for m in range(size):
        #         pt = struct.unpack("<dd", size)
        #         poly.append(pt)
        #     polys.append(poly)

        # return polys


class TestPolys(unittest.TestCase):
    def setUp(self):
        write_polys("polys.bin", polys)

    def tearUp(self):
        os.remove("polys.bin")

    def test_read(self):
        header = read_polys("polys.bin")
        # print(read_polys("polys.bin"))
        # polys2 = read_polys("polys.bin")
        # self.assertEqual(polys, polys2)
        self.assertEqual(make_header(polys), header)


if __name__ == "__main__":
    unittest.main()
