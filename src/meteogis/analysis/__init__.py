"""
Statistical and spatial analysis functions (SPI, SPEI, IDW, kriging, zonal stats).
"""

from .spi import spi
from .spei import spei
from .idw import idw

# Not yet implemented — uncomment as each is filled in:
# from .kriging import kriging
# from .zonal import zonal_stats

__all__ = [
    "spi",
    "spei",
    "idw",
]