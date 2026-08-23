import os
import geopandas as gpd

def buffer(input_file, buffer_distance=0.1):

    ext = os.path.splitext(input_file)[1].lower()
    
    if ext in (".geojson", ".gpkg", ".shp", ".zip"):
        gdf = gpd.read_file(input_file)

        if gdf.crs is None:
            raise ValueError("Input file must have a valid CRS.")

        buffered = gdf.buffer(buffer_distance)
        buffered_gdf = gpd.GeoDataFrame(geometry=buffered, crs=gdf.crs)
        return buffered_gdf
    else:
        raise ValueError(f"Unsupported file type: {ext}")
    return buffered_gdf