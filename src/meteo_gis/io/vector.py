
# Importing the drivers package registers every driver (see drivers/__init__.py).

from meteo_gis.io import drivers  # noqa: F401
from meteo_gis.io.registry import get_driver


def read_vector(path):
    """
    Read a vector dataset, auto-dispatching on file extension.

    Returns
    -------
    list[tuple[shapely.Geometry, dict]]
    """
    
    # if path.lower().endswith(".zip"):
    #     path = resolve_archive(path)
        
    driver = get_driver(path)
    return driver.read(path)


def write_vector(dataset, path, **kwargs):
    """
    Write a vector dataset, auto-dispatching on file extension.

    Parameters
    ----------
    dataset : list[tuple[shapely.Geometry, dict]]
    path : str
    
    Kwargs
    ------
    geometry_mode : str, default "representative_point"
    layer_name : str, optional
    layer_title : str, optional
    """
    driver = get_driver(path)
    driver.write(dataset, path, **kwargs)
    
    
    