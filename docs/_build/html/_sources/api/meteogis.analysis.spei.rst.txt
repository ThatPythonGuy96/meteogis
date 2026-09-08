SPEI
====

.. automodule:: meteogis.analysis.spei
   :members:
   :show-inheritance:
   :undoc-members:


SPEI analysis usage example
---------------------------

.. code-block:: python
   :linenos:
   :dedent: 0

   import matplotlib.pyplot as plt
   import matplotlib.dates as mdates
   import numpy as np
   from meteogis.read_file import read_file
   from meteogis.analysis.spei import spei

   ds = read_file(Rainfall_Evaporation_1993_2023.csv)

   times = [3, 6, 9, 12]
   for i in times:
      ds["spei_" + str(i)] = spei(
         ds["precipitation"], ds["evapotranspiration"], i
      )

   # Plot SPEI values
   fig, axes = plt.subplots(nrows=4, figsize=(15, 10))
   plt.subplots_adjust(hspace=0.15)

   for i, ax in enumerate(axes):
      col_scheme = np.where(ds["spei_" + str(times[i])] > 0, "b", "r")

      ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
      ax.bar(
         ds.index,
         ds["spei_" + str(times[i])],
         width=25,
         align="center",
         color=col_scheme,
         label="SPEI " + str(times[i]),
      )
      ax.axhline(y=0, color="k")
      ax.xaxis.set_major_locator(mdates.YearLocator(2))
      ax.legend(loc="upper right")
      ax.set_yticks(range(-3, 4))
      ax.set_yticklabels(range(-3, 4))
      ax.set_ylabel("SPEI", fontsize=12)