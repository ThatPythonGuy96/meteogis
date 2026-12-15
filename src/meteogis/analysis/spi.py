import numpy as np
import pandas as pd
import xarray as xr
from scipy import stats as st

def spi(data, thresh, dimension="time"):
    """
    Compute the Standardized Precipitation Index.

    Parameters
    ----------
    data : xarray.DataArray | xarray.Dataset | pandas.Series
        Precipitation data.
        - DataArray: any number of dimensions (e.g. time, lat, lon).
        - Dataset: not accepted directly — pass a variable,
          e.g. spi(ds["rainfall"], thresh).
        - Series: a single time series (e.g. read from CSV), indexed
          by date/time.
    thresh : int
        Rolling window length (number of time steps), e.g. 1, 3, 6, 9, 12 or 24.
    dimension : str, default "time"
        Name of the time dimension in `data` (ignored for a pandas
        Series, which uses its own index).

    Returns
    -------
    Same type as the input: pandas.Series if a Series was passed in,
    xarray.DataArray otherwise.
    """
    if isinstance(data, xr.Dataset):
        raise TypeError(
            "spi() expects a DataArray or pandas Series, not a Dataset. "
            "Select a variable first, e.g. spi(ds['rfe'], thresh)."
        )

    is_series = isinstance(data, pd.Series)
    if is_series:
        da = xr.DataArray(data.values, dims=[dimension], coords={dimension: data.index})
    else:
        da = data

    # Rolling mean
    da_ma = da.rolling({dimension: thresh}, center=False).mean()

    # Avoid log(0) / log(negative) — same guard the CSV version already had
    epsilon = 1e-6
    da_ma_safe = da_ma.where(da_ma > 0, epsilon)
    da_ln = np.log(da_ma_safe)

    da_mu = da_ma.mean(dimension)
    da_sum = da_ln.sum(dimension)

    # n must skip the initial (thresh - 1) steps that have no full window yet —
    # dimension-agnostic, unlike positional slicing (works for 1D or N-D)
    n = da_ln.isel({dimension: slice(thresh - 1, None)}).count(dimension)

    A = np.log(da_mu) - (da_sum / n)
    alpha = (1 / (4 * A)) * (1 + (1 + (4 * A) / 3) ** 0.5)
    beta = da_mu / alpha

    gamma = xr.apply_ufunc(
        lambda data, a, scale: st.gamma.cdf(data, a=a, scale=scale),
        da_ma, alpha, beta,
    )
    norm_spi = xr.apply_ufunc(
        lambda data: st.norm.ppf(data, loc=0, scale=1),
        gamma,
    )

    if is_series:
        return pd.Series(norm_spi.values, index=data.index, name="spi")
    return norm_spi
