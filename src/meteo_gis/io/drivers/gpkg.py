from meteo_gis.io.drivers.ogr_driver import OGRDriver
from meteo_gis.io.registry import register


@register
class GeoPackageDriver(OGRDriver):
    name = "GPKG"
    extensions = [".gpkg"]
    ogr_driver_name = "GPKG"
    
    
    
    