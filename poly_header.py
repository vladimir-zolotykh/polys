#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# PYTHON_ARGCOMPLETE_OK
import struct


class StructField:
    def __init__(self, format, offset):
        self.format = format
        self.offset = offset

    def __get__(self, instance, owner):
        if instance is None:
            return self
        else:
            # fmt: off
            r = struct.unpack_from(self.format, instance._buffer[self.offset:])
            # fmt: on
            return r[0] if len(r) == 1 else r


class Structure:
    def __init__(self, byte_data):
        self._buffer = memoryview(byte_data)


class PolyHeader(Structure):
    file_code = StructField("<i", 0)
    min_x = StructField("<d", 4)
    max_x = StructField("<d", 12)
    min_y = StructField("<d", 20)
    max_y = StructField("<d", 28)
    num_polys = StructField("<i", 36)
