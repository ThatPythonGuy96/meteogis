# Importing each driver module here runs its @register decorator.
# This is the single place new drivers need to be added — nothing
# else should import individual driver modules directly.
from meteogis.io.drivers import geojson, shapefile, csv, gtiff, gpkg, nc  #noqa: F401


__all__ = [
    "geojson",
    "shapefile",
    "csv",
    "gtiff",
    "gpkg",
    "nc",
]