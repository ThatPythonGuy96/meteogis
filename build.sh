#!/bin/bash

echo "Building the package..."
python -m build

echo "Uploading to PyPI..."
python -m twine upload dist/*

echo "Build and upload complete! 🎉"