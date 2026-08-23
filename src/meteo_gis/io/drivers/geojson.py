import json
from shapely.geometry import shape
from meteo_gis.io.registry import register
from meteo_gis.io.drivers.driver import Driver
from meteo_gis.io.drivers.ogr_driver import OGRDriver


@register
class GeoJSONDriver(OGRDriver):
    name = "GeoJSON"
    extensions = [".geojson", ".json"]
    ogr_driver_name = "GeoJSON"


# @register
# class GeoJSONDriver(Driver):

#     name = "GeoJSON"
#     extensions = [".geojson", ".json"]

#     def write(self, dataset, path):
#         features = []

#         for geometry, properties in dataset:
#             features.append({
#                 "type": "Feature",
#                 "geometry": geometry.__geo_interface__,
#                 "properties": properties or {}
#             })

#         collection = {
#             "type": "FeatureCollection",
#             "features": features
#         }

#         with open(path, "w", encoding="utf-8") as f:
#             json.dump(collection, f)

#     def read(self, path):
#         with open(path, "r", encoding="utf-8") as f:
#             collection = json.load(f)

#         dataset = []
#         for feature in collection.get("features", []):
#             geometry = shape(feature["geometry"])
#             properties = feature.get("properties", {})
#             dataset.append((geometry, properties))

#         return dataset



