# Meteo GIS

**Meteo GIS** is a lightweight Python toolkit for geospatial processing and climate index analysis. It provides utilities for raster/vector conversion, geospatial file handling, and hydrometeorological indices like SPI and SPEI.

## Features

- Climate index analysis
  - Standardized Precipitation Index (`SPI`)
  - Standardized Precipitation-Evapotranspiration Index (`SPEI`)
- Geospatial conversion utilities
  - NetCDF to CSV
  - CSV to GeoJSON
  - Shapefile to GeoJSON
  - WKT and KML conversion support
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

> Additional dependencies such as `pandas`, `scipy`, `netCDF4`, `shapely`, and `fiona` may be required for specific conversion and analysis modules.

## Installation

```bash
pip install meteogis .
```

## Quick Start

Import tools directly from the package or from the submodules:

```python
from meteo_gis.analysis.spi import spi
from meteo_gis.analysis.spei import spei
from meteo_gis.convert.geojson import to_geojson
from meteo_gis.convert.csv import to_csv
from meteo_gis.convert.shp import to_geojson as shp_to_geojson

# Example: compute SPI from a pandas Series or xarray-like object
spi_values = spi(ds, thresh=3)

# Example: compute SPEI from precipitation and PET series
spei_values = spei(preci, pet, window=6)

# Example: convert CSV points to GeoJSON
geojson_path = to_geojson(csv_file, longitude_column="lon", latitude_column="lat")

# Example: convert a shapefile to GeoJSON
geojson_from_shp = shp_to_geojson(shp_file_path)
```

## Project Structure

- `src/meteo_gis/analysis/` — climate and hydrological index functions
- `src/meteo_gis/convert/` — format conversion utilities
- `src/meteo_gis/raster/` — raster processing helpers
- `src/meteo_gis/vector/` — vector geometry operations
- `src/meteo_gis/io/` — read/write helpers for geospatial data
- `src/meteo_gis/utils/` — shared utility functions

## Contributing

Contributions are welcome.

1. Fork the repository
2. Create a feature branch
3. Add or update tests and documentation
4. Submit a pull request

## License

This project is licensed under the MIT License.

## Author

David Akinduyile — thatpythonguy96@gmail.com

MeteoGIS
│
├── Geospatial infrastructure
│      │
│      ├── GeoPandas
│      ├── Rasterio
│      ├── Shapely
│      ├── PyProj
│      └── Xarray
│
└── Meteorological intelligence
       │
       ├── SPI
       ├── SPEI
       ├── drought indices
       ├── climatology
       ├── anomalies
       ├── rainfall analysis
       ├── temperature indices
       ├── interpolation
       ├── spatial climate analysis
       └── extreme-event analysis