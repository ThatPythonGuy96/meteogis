import os

import geopandas as gpd

from meteogis.io.drivers.driver import Driver


class OGRDriver(Driver):
    """
    Base class for vector drivers backed by GDAL/OGR vector formats,
    accessed through geopandas + pyogrio instead of raw osgeo bindings.

    Subclasses set `name`, `extensions` (from Driver), and
    `ogr_driver_name` (the OGR driver short name, e.g. "GeoJSON",
    "ESRI Shapefile", "GPKG" — the same strings GDAL/OGR has always
    used; pyogrio resolves them without a separately installed libgdal).

    Geometries crossing this boundary are always Shapely objects — OGR
    geometries never leak out to callers, same as before.
    """

    ogr_driver_name = None

    def write(self, dataset, path, crs=None):
        geometries = [geometry for geometry, _ in dataset]

        # NOTE: mirrors the old OGR-backed behaviour — every property
        # value is stringified, so numeric typing doesn't round-trip.
        # Revisit if a consumer needs typed fields (e.g. infer
        # int/float from the first non-null value per key).
        properties = []
        for _, props in dataset:
            row = {}
            for key, value in (props or {}).items():
                row[key] = None if value is None else str(value)
            properties.append(row)

        # Shapefiles/GeoJSON get overwritten cleanly by to_file; GPKG
        # would otherwise add a second layer of the same name on top
        # of an existing file, so clear it first for a clean overwrite.
        if self.ogr_driver_name == "GPKG" and os.path.exists(path):
            os.remove(path)

        gdf = gpd.GeoDataFrame(properties, geometry=geometries, crs=crs)
        gdf.to_file(path, driver=self.ogr_driver_name, engine="pyogrio")

    def read(self, path):
        print(path)
        try:
            gdf = gpd.read_file(path)
        except Exception as exc:
            raise FileNotFoundError(f"Unable to open dataset: {path} {exc}") from exc

        geom_col = gdf.geometry.name
        records = gdf.drop(columns=geom_col).to_dict("records")

        return list(zip(gdf.geometry, records))
    
    
    