"""Small netCDF C reader restricted to the requested numeric one-dimensional GLM variables."""

import ctypes as c
import ctypes.util

import numpy as np


def readfile(
    path,
    variables=(
        "group_time_offset",
        "group_lat",
        "group_lon",
        "group_energy",
        "group_quality_flag",
    ),
):
    n = c.CDLL(ctypes.util.find_library("netcdf") or "libnetcdf.so")

    def chk(v):
        if v:
            raise ValueError(f"netCDF error {v} at {path}")

    i = c.c_int()
    chk(n.nc_open(str(path).encode(), 0, c.byref(i)))
    try:
        arrays = []
        for k in variables:
            j = c.c_int()
            chk(n.nc_inq_varid(i, k.encode(), c.byref(j)))
            dim = c.c_int()
            l = c.c_size_t()
            nd = c.c_int()
            chk(n.nc_inq_varndims(i, j, c.byref(nd)))
            if nd.value != 1:
                raise ValueError(k)
            chk(n.nc_inq_vardimid(i, j, c.byref(dim)))
            chk(n.nc_inq_dimlen(i, dim, c.byref(l)))
            a = np.empty(l.value, float)
            chk(n.nc_get_var_double(i, j, a.ctypes.data_as(c.POINTER(c.c_double))))
            u = c.create_string_buffer(64)
            if n.nc_inq_attlen(i, j, b"_Unsigned", c.byref(l)) == 0:
                if l.value >= 64:
                    raise ValueError(k)
                chk(n.nc_get_att_text(i, j, b"_Unsigned", u))
                if u.value == b"true":
                    typ = c.c_int()
                    chk(n.nc_inq_vartype(i, j, c.byref(typ)))
                    a[a < 0] += {1: 256, 3: 65536, 4: 4294967296}[typ.value]
            for attr in (b"scale_factor", b"add_offset"):
                if n.nc_inq_attlen(i, j, attr, c.byref(l)) == 0:
                    if l.value != 1:
                        raise ValueError(k)
                    v = c.c_double()
                    chk(n.nc_get_att_double(i, j, attr, c.byref(v)))
                    if attr == b"scale_factor":
                        a *= v.value
                    else:
                        a += v.value
            arrays.append(a)
        return arrays
    finally:
        chk(n.nc_close(i))
