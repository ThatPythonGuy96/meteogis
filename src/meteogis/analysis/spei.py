import numpy as np
import pandas as pd
from scipy import stats as st

def spei(preci, pet, window):
    """
    Calculate the Standardized Precipitation-Evapotranspiration Index (SPEI).

    Parameters:
        :param precipitation: pandas Series, precipitation data.
        
        :param pet: pandas Series, potential evapotranspiration data.
        
        :param window: int, rolling window size in months.

    Returns:
        :param spei: pandas Series, SPEI values.
    """
    # Calculate the water balance (D = P - PET)
    deficit = preci - pet

    # Rolling sum over the specified window
    rolling_deficit = deficit.rolling(window=window, min_periods=1).sum()

    # Fit Gamma distribution to rolling sums
    epsilon = 1e-6  # Small value to substitute for zeros
    rolling_deficit_safe = rolling_deficit.replace(0, epsilon)  # Avoid log issues with zeros
    
    gamma_cdf = st.gamma.cdf(
        rolling_deficit_safe, a=2, scale=1
    )  # Example params, adjust as needed

    # Clip values to avoid -inf/inf
    gamma_cdf = np.clip(gamma_cdf, 1e-6, 1 - 1e-6)

    # Convert CDF to standard normal distribution (z-scores)
    norm_spei = st.norm.ppf(gamma_cdf)

    return pd.Series(norm_spei, index=preci.index)



