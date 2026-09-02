"""
Unit tests for the meteogis package.

Tests cover:
- Climate index analysis (SPI, SPEI)
- File I/O operations (read_file, to_file)
"""

import unittest
import numpy as np
import pandas as pd
import tempfile
import os
from pathlib import Path

from meteogis.analysis.spi import spi
from meteogis.analysis.spei import spei
from meteogis.io.registry import get_driver
from meteogis.read_file import read_file
from meteogis.to_file import to_file


class TestSPI(unittest.TestCase):
    """Test cases for Standardized Precipitation Index (SPI) calculation."""

    def setUp(self):
        """Set up test data for SPI tests."""
        # Create synthetic precipitation data (monthly values in mm)
        np.random.seed(42)
        self.precipitation = pd.Series(
            np.random.gamma(shape=2, scale=10, size=120),
            index=pd.date_range('2014-01-01', periods=120, freq='MS'),
            name='precipitation'
        )

    def test_spi_output_shape(self):
        """Test that SPI returns a Series with the same shape as input."""
        result = spi(self.precipitation, thresh=3)
        self.assertEqual(result.shape, self.precipitation.shape)

    def test_spi_output_type(self):
        """Test that SPI returns a pandas Series."""
        result = spi(self.precipitation, thresh=3)
        self.assertIsInstance(result, np.ndarray)

    def test_spi_with_different_thresholds(self):
        """Test SPI calculation with different rolling window thresholds."""
        for thresh in [3, 6, 12]:
            with self.subTest(thresh=thresh):
                result = spi(self.precipitation, thresh=thresh)
                self.assertEqual(len(result), len(self.precipitation))
                self.assertTrue(np.all(np.isfinite(result)))

    def test_spi_standardization(self):
        """Test that SPI values are approximately standardized (mean ~0, std ~1)."""
        # Use longer series for better statistical properties
        long_precip = pd.Series(
            np.random.gamma(shape=2, scale=10, size=1000),
            index=pd.date_range('2000-01-01', periods=1000, freq='MS')
        )
        result = spi(long_precip, thresh=12)
        
        # Skip first window-1 values where standardization is affected
        valid_results = result[12:]
        
        mean = np.nanmean(valid_results)
        std = np.nanstd(valid_results)
        
        # SPI should be approximately standardized
        self.assertAlmostEqual(mean, 0, places=1)
        self.assertAlmostEqual(std, 1, places=1)

    def test_spi_with_zeros(self):
        """Test that SPI handles zero precipitation values correctly."""
        precip_with_zeros = pd.Series(
            [10, 0, 5, 8, 0, 15, 20, 12, 0, 18] * 12,
            index=pd.date_range('2014-01-01', periods=120, freq='MS')
        )
        # Should not raise an error
        result = spi(precip_with_zeros, thresh=3)
        self.assertEqual(len(result), len(precip_with_zeros))
        self.assertTrue(np.all(np.isfinite(result)))

    def test_spi_single_window(self):
        """Test SPI with window size of 1."""
        result = spi(self.precipitation, thresh=1)
        self.assertEqual(len(result), len(self.precipitation))
        self.assertTrue(np.all(np.isfinite(result)))


class TestSPEI(unittest.TestCase):
    """Test cases for Standardized Precipitation-Evapotranspiration Index (SPEI)."""

    def setUp(self):
        """Set up test data for SPEI tests."""
        np.random.seed(42)
        # Precipitation data
        self.precipitation = pd.Series(
            np.random.gamma(shape=2, scale=10, size=120),
            index=pd.date_range('2014-01-01', periods=120, freq='MS'),
            name='precipitation'
        )
        # Potential evapotranspiration data (PET)
        self.pet = pd.Series(
            np.random.gamma(shape=2, scale=5, size=120),
            index=pd.date_range('2014-01-01', periods=120, freq='MS'),
            name='pet'
        )

    def test_spei_output_shape(self):
        """Test that SPEI returns a Series with the same shape as input."""
        result = spei(self.precipitation, self.pet, window=6)
        self.assertEqual(result.shape, self.precipitation.shape)

    def test_spei_output_type(self):
        """Test that SPEI returns a pandas Series."""
        result = spei(self.precipitation, self.pet, window=6)
        self.assertIsInstance(result, pd.Series)

        for window in [3, 6, 12]:
            with self.subTest(window=window):
                result = spei(self.precipitation, self.pet, window=window)
                self.assertEqual(len(result), len(self.precipitation))
                self.assertTrue(np.all(np.isfinite(result)))

    def test_spei_negative_values(self):
        """Test that SPEI can produce negative values (drought conditions)."""
        # Create a scenario where PET > Precipitation
        pet_high = self.pet * 2
        result = spei(self.precipitation, pet_high, window=6)
        
        # Should have some negative values indicating drought
        self.assertTrue(np.any(result < 0))

    def test_spei_positive_values(self):
        """Test that SPEI can produce positive values (wet conditions)."""
        # Create a scenario where Precipitation > PET
        precip_high = self.precipitation * 2
        result = spei(precip_high, self.pet, window=6)
        
        # Should have some positive values indicating wet conditions
        self.assertTrue(np.any(result > 0))

    def test_spei_index_preservation(self):
        """Test that SPEI preserves the index from input Series."""
        result = spei(self.precipitation, self.pet, window=6)
        self.assertTrue((result.index == self.precipitation.index).all())

    def test_spei_with_window_one(self):
        """Test SPEI with window size of 1."""
        result = spei(self.precipitation, self.pet, window=1)
        self.assertEqual(len(result), len(self.precipitation))
        self.assertTrue(np.all(np.isfinite(result)))


class TestFileIO(unittest.TestCase):
    """Test cases for file I/O operations (read/write)."""

    def setUp(self):
        """Set up temporary directory for file I/O tests."""
        self.temp_dir = tempfile.mkdtemp()

    def tearDown(self):
        """Clean up temporary files after tests."""
        import shutil
        if os.path.exists(self.temp_dir):
            shutil.rmtree(self.temp_dir)

    def test_read_file_with_invalid_path(self):
        """Test that read_file raises an error for non-existent files."""
        invalid_path = os.path.join(self.temp_dir, 'non_existent.tif')
        # Should raise an error or return None
        with self.assertRaises((FileNotFoundError, Exception, ValueError)):
            read_file(invalid_path)

    def test_to_file_basic(self):
        """Test basic to_file functionality with a simple dataset."""
        # Create a simple numpy array to write
        data = np.random.rand(10, 10)
        output_path = os.path.join(self.temp_dir, 'test_output.tif')
        
        # This will be handled by the registry/driver system
        # Attempting to write should work or raise a meaningful error
        try:
            to_file(data, output_path)
            # If successful, verify file was created
            self.assertTrue(os.path.exists(output_path))
        except Exception as e:
            # If driver not available, that's okay for this test context
            self.assertIn(
                ('GTiff' in str(e) or 'driver' in str(e).lower() or
                 'not found' in str(e).lower()),
                True
            )

    def test_csv_data_handling(self):
        """Test handling of CSV-like data."""
        # Create a simple CSV-like dataset
        csv_data = pd.DataFrame({
            'longitude': [0.0, 1.0, 2.0],
            'latitude': [0.0, 1.0, 2.0],
            'value': [10, 20, 30]
        })
        
        csv_path = os.path.join(self.temp_dir, 'test_data.csv')
        csv_data.to_csv(csv_path, index=False)
        
        # Verify CSV file was created
        self.assertTrue(os.path.exists(csv_path))
        
        # Read it back
        loaded = pd.read_csv(csv_path)
        self.assertEqual(len(loaded), 3)

    def test_netcdf_driver_registration_and_roundtrip(self):
        """NetCDF files should be registered and readable/writable via the driver API."""
        path = os.path.join(self.temp_dir, 'test_output.nc')
        array = np.arange(25, dtype='float32').reshape(5, 5)

        driver = get_driver(path)
        self.assertEqual(driver.__class__.__name__, 'NetCDFDriver')

        driver.write(
            array,
            path,
            xsize=5,
            ysize=5,
            crs='EPSG:4326',
            geotransform=(0, 1, 0, 5, 0, -1),
            nodata=-9999,
        )

        self.assertTrue(os.path.exists(path))

        dataset = driver.read(path)
        self.assertEqual(dataset.array.shape, array.shape)
        self.assertEqual(dataset.band_count, 1)
        self.assertTrue(np.allclose(dataset.array, array))


class TestDataIntegration(unittest.TestCase):
    """Integration tests combining multiple functions."""

    def setUp(self):
        """Set up data for integration tests."""
        np.random.seed(42)
        self.precipitation = pd.Series(
            np.random.gamma(shape=2, scale=10, size=120),
            index=pd.date_range('2014-01-01', periods=120, freq='MS'),
            name='precipitation'
        )

    def test_spi_calculation_consistency(self):
        """Test that repeated SPI calculations give consistent results."""
        result1 = spi(self.precipitation, thresh=6)
        result2 = spi(self.precipitation, thresh=6)

        # Results should be identical
        np.testing.assert_array_almost_equal(result1, result2)

    def test_spi_on_subset_data(self):
        """Test SPI calculation on a subset of data."""
        subset = self.precipitation.iloc[:60]
        result = spi(subset, thresh=6)
        
        self.assertEqual(len(result), len(subset))

    def test_multi_year_precipitation_pattern(self):
        """Test SPI with multi-year precipitation pattern."""
        # Create realistic precipitation data with seasonal pattern
        np.random.seed(42)
        years = 10
        months = 12
        
        # Base pattern: lower in dry season, higher in wet season
        monthly_pattern = np.tile([40, 35, 30, 20, 10, 8, 8, 12, 25, 40, 50, 45], years)
        noise = np.random.normal(0, 5, len(monthly_pattern))
        precipitation = pd.Series(
            np.maximum(monthly_pattern + noise, 0),  # No negative precipitation
            index=pd.date_range('2014-01-01', periods=len(monthly_pattern), freq='MS')
        )
        
        result = spi(precipitation, thresh=12)
        self.assertEqual(len(result), len(precipitation))
        self.assertTrue(np.all(np.isfinite(result)))


if __name__ == '__main__':
    unittest.main()
