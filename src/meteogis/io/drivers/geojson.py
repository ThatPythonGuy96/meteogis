import json
from shapely.geometry import shape
from meteogis.io.registry import register
from meteogis.io.drivers.driver import Driver
from meteogis.io.drivers.ogr_driver import OGRDriver


@register
class GeoJSONDriver(OGRDriver):
    name = "GeoJSON"
    extensions = [".geojson", ".json"]
    ogr_driver_name = "GeoJSON"

