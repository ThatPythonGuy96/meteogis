SPI
===

**SPI** is a widely used drought index that quantifies the precipitation deficit for 
multiple timescales. It is based on the probability of precipitation for a given 
location and time period, allowing for the assessment of drought severity and duration.

.. automodule:: meteogis.analysis.spi
   :members:
   :show-inheritance:
   :undoc-members:


SPI analysis usage example
---------------------------

.. code-block:: python
   :linenos:
   :dedent: 0

   import matplotlib.pyplot as plt
   import matplotlib.dates as mdates
   import numpy as np
   from meteogis.read_file import read_file
   from meteogis.analysis.spi import spi

   ds = read_file("Rainfall_1993_2023.nc", variable="rainfall")

   times = [1, 3, 6, 9, 12]
   for i in times:
      x = spi(ds, i, 'time')
      ds['spi_'+str(i)] = x

   # Plot SPI values
   fig, axes = plt.subplots(nrows=5, figsize=(15, 12), sharex=True)
   plt.subplots_adjust(hspace=0.15)

   for i, ax in enumerate(axes):
      col_scheme = np.where(ds["spi_" + str(times[i])] > 0, "b", "r")

      ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
      ax.bar(
         ds.index,
         ds["spi_" + str(times[i])],
         width=25,
         align="center",
         color=col_scheme,
         label="SPI " + str(times[i]),
      )
      ax.axhline(y=0, color="k")
      ax.xaxis.set_major_locator(mdates.YearLocator(2))
      ax.legend(loc="upper right")
      ax.set_yticks(range(-3,4), range(-3,4))
      ax.set_ylabel("SPI", fontsize=12)
      