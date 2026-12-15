from meteogis.io.registry import register
from meteogis.io.drivers.driver import Driver
from meteogis.io.raster import RasterDataset, write_raster
import xarray as xr

@register
class NetCDFDriver(Driver):
    """
    Raster driver for NetCDF/HDF-style datasets, backed by xarray.

    Unlike GTiffDriver (which deals in flat 2D/3D arrays via
    RasterDataset), NetCDF's real value is its labeled dimensions
    (time, lat, lon) and multiple named variables — so read() returns
    native xarray objects instead of flattening those away. This is
    what analysis functions like spi()/spei() expect: a DataArray with
    a real "time" dimension, not a plain numpy array.
    """


    name = "NetCDF"
    extensions = [".nc", ".nc4", ".cdf", ".netcdf"]


    def read(self, path, variable=None, **kwargs):
        """
        Parameters
        ----------
        path : str
        variable : str, optional
            Name of a single variable to select (e.g. "precipitation").
            If omitted, the whole file is returned as a Dataset — handy
            for inspecting what's available first:
                ds = NetCDFDriver().read(path)
                list(ds.variables)
        **kwargs
            Forwarded to xarray.open_dataset() (e.g. engine="netcdf4",
            chunks=... for dask-backed lazy loading).

        Returns
        -------
        xarray.DataArray if `variable` is given, else xarray.Dataset.
        """
        
        ds = xr.open_dataset(path, **kwargs)
        if variable is not None:
            if variable not in ds.variables:
                raise ValueError(
                    f"Variable '{variable}' not found in {path}. "
                    f"Available: {list(ds.data_vars)}"
                )
            return ds[variable]
        return ds


    def write(self, dataset, path, variable_name=None, mode="w", **kwargs):
        """
        Parameters
        ----------
        dataset : xarray.DataArray | xarray.Dataset | RasterDataset | np.ndarray
            Preferred: a DataArray or Dataset (e.g. straight from read(),
            or the output of spi()/spei()) — written natively via
            xarray's own NetCDF writer, preserving dims/coords/attrs.
            Also accepted for convenience: a RasterDataset or plain
            array (falls back to the flat-grid raster writer — loses
            variable naming and any extra dims, but works for simple
            single-band grids with no time/variable structure).
        path : str
        variable_name : str, optional
            Required only when `dataset` is a DataArray with no `.name`
            set — the name it's saved under inside the .nc file.
        mode : str, default "w"
            Passed to Dataset.to_netcdf() ("w" to overwrite, "a" to
            append to an existing file's variables).
        **kwargs
            Forwarded to Dataset.to_netcdf() (e.g. engine="netcdf4",
            encoding=...).

        Returns
        -------
        str
            The path written to.
        """
        
        if isinstance(dataset, xr.DataArray):
            name = dataset.name or variable_name
            if name is None:
                raise ValueError(
                    "DataArray has no .name set — pass variable_name= "
                    "to say what it should be called in the .nc file."
                )
            dataset = dataset.to_dataset(name=name)

        if isinstance(dataset, xr.Dataset):
            dataset.to_netcdf(path, mode=mode, **kwargs) #nofa: F401
            return path

        # Fallback for a plain grid with no xarray structure at all —
        # loses variable naming, extra dims, and CF metadata, but lets
        # a bare RasterDataset/array still get written somewhere.
        if isinstance(dataset, RasterDataset):
            params = {
                "xsize": dataset.xsize,
                "ysize": dataset.ysize,
                "band_count": dataset.band_count,
                "crs": dataset.crs,
                "geotransform": dataset.geotransform,
                "nodata": dataset.nodata,
            }
            array = dataset.array
        else:
            params = {}
            array = dataset

        params.setdefault("driver", "NETCDF")
        params.update(kwargs)
        return write_raster(array, path, **params)

    