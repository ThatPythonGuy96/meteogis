from meteo_gis.io.registry import get_driver
from meteo_gis.io.raster import read_raster


def read_file(file_path, **kwargs):
    """
    Read a file (raster or vector), auto-dispatching on file extension.

    Tries the driver registry first (covers every registered vector
    format, plus .tif/.tiff via GTiffDriver). Falls back to GDAL's
    generic raster reader for formats with no registered driver
    (.nc, .hdf, .img, etc.) — GDAL auto-detects those on its own.

    Parameters
    ----------
    file_path : str
        Path to the file to read.
    **kwargs
        Forwarded to the matching driver's read() (or read_raster()
        on fallback).

    Returns
    -------
    Vector: tuple[list[tuple[shapely.Geometry, dict]], str | None] — (dataset, crs)
    Raster (via a registered driver, e.g. .tif): whatever that driver's
        read() returns (currently the raw gdal.Dataset for GTiffDriver).
    Raster (fallback, e.g. .nc): raw gdal.Dataset.
    """
    try:
        driver = get_driver(file_path)
        return driver.read(file_path, **kwargs)
    except ValueError:
        return read_raster(file_path, **kwargs)
