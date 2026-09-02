import numpy as np
import pandas as pd
import xarray as xr
from scipy import stats as st

# def spi(ds, thresh):

#     """
#     Calculate the Standardized Precipitation Index (SPI).
    
#     Parameters:
#         :param ds: pandas Series, precipitation data.
        
#         :param thresh: int, rolling window size in months.
    
#     Returns:
#         :param spi: pandas Series, SPI values.
#     """
    
#     #Rolling Mean
#     ds_ma = ds.rolling(window=thresh, min_periods=1, center=False).mean()

#     # Replace zeros in rolling mean with a small value to avoid log issues
#     epsilon = 1e-6  # Small value to substitute for zeros
#     ds_ma_safe = ds_ma.replace(0, epsilon)
    
#     #Nutural log of M. A.
#     ds_In = np.log(ds_ma_safe)

#     ds_mu = ds_ma.mean()

#     #summation of log of M. A.
#     ds_sum = ds_In.sum()

#     #computing for gamma distribution
#     n = len(ds_In)
#     A = np.log(ds_mu) - (ds_sum/n)
#     alpha = (1 / (4 * A) ) * (1 + (1 + (4 * A) / 3) ** 0.5)
#     beta = ds_mu/alpha

#     #gamm distribution (CDF)
#     gamma = st.gamma.cdf(ds_ma, a=alpha, scale=beta)

#     #SPI (Inverse of CDF)
#     norm_spi = st.norm.ppf(gamma, loc=0, scale=1)

#     return norm_spi 


def spi(data, thresh, dim="time"):
    """
    Compute the Standardized Precipitation Index.

    Parameters
    ----------
    data : xarray.DataArray | xarray.Dataset | pandas.Series
        Precipitation data.
        - DataArray: any number of dimensions (e.g. time, lat, lon).
        - Dataset: not accepted directly — pass a variable,
          e.g. spi(ds["rfe"], thresh).
        - Series: a single time series (e.g. read from CSV), indexed
          by date/time.
    thresh : int
        Rolling window length (number of time steps), e.g. 3, 6, 12.
    dim : str, default "time"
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
        da = xr.DataArray(data.values, dims=[dim], coords={dim: data.index})
    else:
        da = data

    # Rolling mean
    da_ma = da.rolling({dim: thresh}, center=False).mean()

    # Avoid log(0) / log(negative) — same guard the CSV version already had
    epsilon = 1e-6
    da_ma_safe = da_ma.where(da_ma > 0, epsilon)
    da_ln = np.log(da_ma_safe)

    da_mu = da_ma.mean(dim)
    da_sum = da_ln.sum(dim)

    # n must skip the initial (thresh - 1) steps that have no full window yet —
    # dimension-agnostic, unlike positional slicing (works for 1D or N-D)
    n = da_ln.isel({dim: slice(thresh - 1, None)}).count(dim)

    A = np.log(da_mu) - (da_sum / n)
    alpha = (1 / (4 * A)) * (1 + (1 + (4 * A) / 3) ** 0.5)
    beta = da_mu / alpha

    gamma = xr.apply_ufunc(
        lambda x, a, scale: st.gamma.cdf(x, a=a, scale=scale),
        da_ma, alpha, beta,
    )
    norm_spi = xr.apply_ufunc(
        lambda x: st.norm.ppf(x, loc=0, scale=1),
        gamma,
    )

    if is_series:
        return pd.Series(norm_spi.values, index=data.index, name="spi")
    return norm_spi



