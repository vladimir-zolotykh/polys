#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# PYTHON_ARGCOMPLETE_OK
import os
from typing import NamedTuple
import struct
import itertools
import unittest
from poly_header import PolyHeader


polys = [
    [(1.0, 2.5), (3.5, 4.0), (2.5, 1.5)],
    [(7.0, 1.2), (5.1, 3.0), (0.5, 7.5), (0.8, 9.0)],
    [(3.4, 6.3), (1.2, 0.5), (4.6, 9.2)],
]


class FileHeader(NamedTuple):
    file_code: int
    min_x: float
    max_x: float
    min_y: float
    max_y: float
    num_polys: int


def make_header() -> FileHeader:
    flattened = list(itertools.chain(*polys))
    file_code = 0x1234
    min_x = min(x for x, _ in flattened)
    max_x = max(x for x, _ in flattened)
    min_y = min(y for _, y in flattened)
    max_y = max(y for _, y in flattened)
    return FileHeader(file_code, min_x, max_x, min_y, max_y, len(polys))


def write_polys(filename: str, polys) -> None:
    fh: FileHeader = make_header()

    with open(filename, "wb") as f:
        f.write(
            struct.pack(
                "<iddddi",
                fh.file_code,
                fh.min_x,
                fh.max_x,
                fh.min_y,
                fh.max_y,
                fh.num_polys,
            )
        )
        for poly in polys:
            f.write(struct.pack("<i", len(poly)))
            for pt in poly:
                f.write(struct.pack("<dd", *pt))


def read_polys(filename: str):
    with open(filename, "rb") as f:
        ph = PolyHeader(f.read(40))
        fh = FileHeader(
            ph.file_code, ph.min_x, ph.max_x, ph.min_y, ph.max_y, ph.num_polys
        )

        polys = []
        for n in range(fh.num_polys):
            poly = []
            size = struct.unpack("<i", f.read(4))[0]
            for m in range(size):
                pt = struct.unpack("<dd", f.read(16))
                poly.append(pt)
            polys.append(poly)
        return fh, polys


class TestPolys(unittest.TestCase):
    def setUp(self):
        write_polys("polys.bin", polys)

    def tearUp(self):
        os.remove("polys.bin")
        # os.remove("header.bin")

    def test_write_header(self):
        with open("header.bin", "wb") as f:
            fh = make_header()
            f.write(
                struct.pack(
                    "<iddddi",
                    fh.file_code,
                    fh.min_x,
                    fh.max_x,
                    fh.min_y,
                    fh.max_y,
                    fh.num_polys,
                )
            )

    def test_read_header(self):
        with open("header.bin", "rb") as f:
            fh = FileHeader(*struct.unpack("<iddddi", f.read(40)))
            self.assertEqual(fh, make_header())

    def test_read_polyheader(self):
        with open("header.bin", "rb") as f:
            ph = PolyHeader(f.read(40))
            file_code = ph.file_code
            min_x = ph.min_x
            max_x = ph.max_x
            min_y = ph.min_y
            max_y = ph.max_y
            num_polys = ph.num_polys
            fh = FileHeader(file_code, min_x, max_x, min_y, max_y, num_polys)
        self.assertEqual(fh, make_header())

    def test_read(self):
        fh, res = read_polys("polys.bin")
        self.assertEqual(make_header(), fh)
        self.assertEqual(polys, res)


if __name__ == "__main__":
    unittest.main()
    # suite = unittest.TestSuite()
    # suite.addTest(TestPolys("test_write_header"))
    # suite.addTest(TestPolys("test_read_polyheader"))
    # unittest.TextTestRunner().run(suite)
