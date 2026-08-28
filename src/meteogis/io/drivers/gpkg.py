from meteogis.io.drivers.ogr_driver import OGRDriver
from meteogis.io.registry import register


@register
class GeoPackageDriver(OGRDriver):
    name = "GPKG"
    extensions = [".gpkg"]
    ogr_driver_name = "GPKG"
    
    
    
    