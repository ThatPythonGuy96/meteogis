"""
meteogis — geospatial and climate-analysis toolkit.
"""

from .analysis import spi, spei, idw
from .read_file import read_file
from .to_file import to_file

# Add these back in as you decouple + fill out each submodule:
# from .raster import clip as clip_raster, ...
# from .vector import clip as clip_vector, ...
# from .utils import ...

__version__ = "0.1.0"

# __all__ = [
#     "spi",
#     "spei",
#     "idw",
#     "read_file",
#     "to_file",
# ]