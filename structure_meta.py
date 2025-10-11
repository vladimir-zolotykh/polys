#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# PYTHON_ARGCOMPLETE_OK
import struct
import poly_header


class StructureMeta(type):
    def __init__(cls, clsname, bases, clsdict):
        fields = getattr(cls, "_fields_", [])
        offset = 0
        byte_order = ""
        for format, field_name in fields:
            if format.startswith(("<", ">", "!", "@")):
                byte_order = format[0]
                format = format[1:]
            format = byte_order + format
            setattr(cls, field_name, poly_header.StructField(format, offset))
            offset += struct.calcsize(format)
        setattr(cls, "struct_size", offset)


class Structure(metaclass=StructureMeta):
    def __init__(self, byte_data):
        self._buffer = memoryview(byte_data)

    @classmethod
    def from_file(cls, fd):
        return cls(fd.read(cls.struct_size))


class PolyHeader(Structure):
    _fields_ = [
        ("<i", "file_code"),
        ("d", "min_x"),
        ("d", "min_y"),
        ("d", "max_x"),
        ("d", "max_y"),
        ("i", "num_polys"),
    ]


# >>> f = open("header.bin", "rb")
# >>> ph = PolyHeader.from_file(f)
# >>> ph.file_code
