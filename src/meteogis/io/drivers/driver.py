

class Driver:
    """
    Base class for vector format drivers.

    Subclasses read/write vector datasets as a list of
    (geometry, properties) tuples, where geometry is a Shapely
    geometry object and properties is a dict of feature attributes.
    """
    name = None
    extensions = []

    def write(self, dataset, path):
        """
        Parameters
        ----------
        dataset : list[tuple[shapely.Geometry, dict]]
        path : str
        """
        raise NotImplementedError

    def read(self, path):
        """
        Returns
        -------
        list[tuple[shapely.Geometry, dict]]
        """
        raise NotImplementedError
    
    
    