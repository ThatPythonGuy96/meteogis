import numpy as np
import os
import geopandas as gpd
import rasterio
from rasterio.mask import mask as rasterio_mask

def clip(input_file, mask_path):
    
    try:
        ext = os.path.splitext(input_file)[1].lower()

        mask_gdf = gpd.read_file(mask_path)

        if ext in (".tif", ".tiff"):
            with rasterio.open(input_file) as src:
                if mask_gdf.crs != src.crs:
                    mask_gdf = mask_gdf.to_crs(src.crs)

                out_image, out_transform = rasterio_mask(src, mask_gdf.geometry, crop=True)

                out_meta = src.meta.copy()
                out_meta.update({
                    "driver": "GTiff",
                    "height": out_image.shape[1],
                    "width": out_image.shape[2],
                    "transform": out_transform,
                })
        else:
            raise ValueError(f"Unsupported file type: {ext}")

        return out_image
    except:
        return f"Error clipping."
    
    