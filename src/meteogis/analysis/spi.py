import numpy as np
from scipy import stats as st

def spi(ds, thresh):
    """
    Calculate the Standardized Precipitation Index (SPI).
    
    Parameters:
        ds: pandas Series, precipitation data.
        
        thresh: int, rolling window size in months.
    
    Returns:
        spi: pandas Series, SPI values.
    """
    
    #Rolling Mean
    ds_ma = ds.rolling(window=thresh, min_periods=1, center=False).mean()

    # Replace zeros in rolling mean with a small value to avoid log issues
    epsilon = 1e-6  # Small value to substitute for zeros
    ds_ma_safe = ds_ma.replace(0, epsilon)
    
    #Nutural log of M. A.
    ds_In = np.log(ds_ma_safe)

    ds_mu = ds_ma.mean()

    #summation of log of M. A.
    ds_sum = ds_In.sum()

    #computing for gamma distribution
    n = len(ds_In)
    A = np.log(ds_mu) - (ds_sum/n)
    alpha = (1 / (4 * A) ) * (1 + (1 + (4 * A) / 3) ** 0.5)
    beta = ds_mu/alpha

    #gamm distribution (CDF)
    gamma = st.gamma.cdf(ds_ma, a=alpha, scale=beta)

    #SPI (Inverse of CDF)
    norm_spi = st.norm.ppf(gamma, loc=0, scale=1)

    return norm_spi