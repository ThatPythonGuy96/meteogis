Meteo GIS
=========


**Meteo GIS** is a lightweight Python toolkit for geospatial processing and climate index analysis. It provides utilities for raster/vector conversion, geospatial file handling, and hydrometeorological indices like SPI and SPEI.

Features
--------

- Climate index analysis
  - Standardized Precipitation Index (`SPI`)
  - Standardized Precipitation-Evapotranspiration Index (`SPEI`)
- Raster utilities
  - Clipping
  - Contour generation
  - Hillshade and raster algebra
  - Polygonize raster data
  - Raster-to-point extraction
- Vector utilities
  - Buffer, clip, dissolve, merge, reproject, simplify, and union features
- I/O helpers for reading and writing geospatial formats

## Requirements

- Python 3.9+
- numpy
- rasterio
- geopandas

Additional dependencies such as ``pandas``, ``scipy``, ``netCDF4``, ``shapely``, and ``fiona`` may be required for specific conversion and analysis modules.

## Installation

.. code-block:: console
    pip install meteogis

## Quick Start

Import tools directly from the package or from the submodules:

.. code-block:: python
   :linenos:
   :dedent: 0

    import numpy as np
    from meteo_gis.analysis.spi import spi
    from meteo_gis.analysis.spei import spei
    from meteo_gis.read_file import read_file
    from meteo_gis.to_file import to_file

    # Example: compute SPI from a pandas Series or xarray-like object
    rainfall = read_file("Rainfall_1990-2024")
    spi_values = spi(ds, thresh=3)

    # Example: compute SPEI from precipitation and PET series
    spei_values = spei(preci, pet, window=6)

    # Write a raster
    array = np.ones((100, 100), dtype="float32")
    to_file(
        array, "rainfall.tif",
        xsize=100, ysize=100,
        crs="EPSG:4326",
        geotransform=(3.0, 0.01, 0, 9.0, 0, -0.01),
    )

    # Write a vector layer
    stations = [
        (Point(3.9, 7.4), {"name": "Ibadan", "rainfall_mm": 120}),
        (Point(7.5, 9.1), {"name": "Abuja", "rainfall_mm": 95}),
    ]
    to_file(stations, "stations.geojson", crs="EPSG:4326")

    # Example: convert a shapefile to GeoJSON
    geojson_from_shp = read_file('ne_10m_geography_regions_polys.shp')

    dataset = read_file("rainfall.tif")
    print(dataset.array.shape, dataset.crs)


## Project Structure

- ``src/meteo_gis/analysis/`` — climate and hydrological index functions
- ``src/meteo_gis/convert/`` — format conversion utilities
- ``src/meteo_gis/raster/`` — raster processing helpers
- ``src/meteo_gis/vector/`` — vector geometry operations
- ``src/meteo_gis/io/`` — read/write helpers for geospatial data
- ``src/meteo_gis/utils/`` — shared utility functions

## Contributing

Contributions are welcome.

# Fork the repository
# Create a feature branch
# Add or update tests and documentation
# Submit a pull request

## License

This project is licensed under the MIT License.

## Author

David Akinduyile — thatpythonguy96@gmail.com