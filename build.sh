#!/bin/bash
set -e

echo "Cleaning old build artifacts..."
rm -rf dist/ build/ *.egg-info

echo "Building the package..."
python -m build

echo "Uploading to PyPI..."
python -m twine upload dist/*

echo "Build and upload complete! 🎉"