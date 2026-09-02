SPI
===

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

   ds = read_file(Rainfall_1993_2023.csv)

   times = [3, 6, 9, 12]
   for i in times:
      x = spi(ds['precipitation'], i)
      ds['spi_'+str(i)] = x

   # Plot SPI values
   fig, axes = plt.subplots(nrows=4, figsize=(15, 10))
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