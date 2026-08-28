# Inverse distance weighting (IDW)

import geopandas as gpd
import numpy as np
import rasterio
from rasterio.transform import from_origin

def inverse_distance_weighting(x, y, z, xi, yi, power=2):
    interpolated_values = np.zeros_like(xi, dtype=float)
    for i in range(len(xi)):
        distances = np.sqrt((x - xi[i])**2 + (y - yi[i])**2)
        with np.errstate(divide='ignore'):
            weights = 1 / (distances**power)
        zero_dist_mask = distances == 0
        if np.any(zero_dist_mask):
            interpolated_values[i] = z[zero_dist_mask][0]
        else:
            interpolated_values[i] = np.sum(weights * z) / np.sum(weights)
    return interpolated_values

def idw(input_path, output_path, attribute, resolution, power: int =2):
    """
    
    Parameters:
        
        input_path: Path to the file to read.
        
        output_path: Path to the file to write.
        
        attribute
        
        resolution
        
        power
    
    Returns:
         
    """
    
    gdf = gpd.read_file(input_path)
    x = gdf.geometry.x
    y = gdf.geometry.y
    z = gdf[attribute]

    xmin, ymin, xmax, ymax = gdf.total_bounds
    xi = np.arange(xmin, xmax, resolution)
    yi = np.arange(ymin, ymax, resolution)
    x_grid, y_grid = np.meshgrid(xi, yi)

    x_flat = x_grid.ravel()
    y_flat = y_grid.ravel()

    interpolated_values = inverse_distance_weighting(
        np.array(x), np.array(y), np.array(z), x_flat, y_flat, power=power
    )

    interpolated_grid = interpolated_values.reshape(x_grid.shape)

    transform = from_origin(xmin, ymax, resolution, resolution)
    
    with rasterio.open(
        output_path,
        "w",
        driver="GTiff",
        height=interpolated_grid.shape[0],
        width=interpolated_grid.shape[1],
        count=1,
        dtype="float32",
        crs=gdf.crs,
        transform=transform,
    ) as dst:
        dst.write(interpolated_grid, 1)


