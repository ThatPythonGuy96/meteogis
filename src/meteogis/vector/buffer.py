import os
import geopandas as gpd

def buffer(input_file, buffer_distance=0.1):
    """_summary

    Args:
        input_file (_type_): _description_
        buffer_distance (float, optional): _description_. Defaults to 0.1.

    Raises:
        ValueError: _description_
        ValueError: _description_

    Returns:
        _type_: _description_
    """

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
    
    