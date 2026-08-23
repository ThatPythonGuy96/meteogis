from meteo_gis.io.registry import register
from meteo_gis.io.drivers.ogr_driver import OGRDriver


@register
class ShapefileDriver(OGRDriver):
    name = "ESRI Shapefile"
    extensions = [".shp"]
    ogr_driver_name = "ESRI Shapefile"
