Installation
============

Easy Installation
-----------------

Meteogis requires Python 3.9+.

.. code-block:: console

    pip install meteogis

This pulls in ``rasterio``, ``geopandas``, ``pyogrio``, ``shapely``, ``pyproj``,
``numpy``, ``pandas``, and ``scipy`` automatically — all of which ship
self-contained wheels, so no separate system GDAL install is needed on
Windows, Linux, or macOS.

Development installation
------------------------

To work on Meteogis itself (e.g. to build these docs or run the test
suite), clone the repo and install it in editable mode:

.. code-block:: console

    git clone https://github.com/Thatpythonguy96/meteogis.git
    cd meteogis
    pip install -e .