from meteogis.io.registry import register
from meteogis.io.drivers.ogr_driver import OGRDriver


@register
class ShapefileDriver(OGRDriver):
    name = "ESRI Shapefile"
    extensions = [".shp"]
    ogr_driver_name = "ESRI Shapefile"
