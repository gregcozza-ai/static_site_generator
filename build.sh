#!/bin/bash
# build script for production (github pages)
REPO_NAME = 'https://github.com/gregcozza-ai/static_site_generator'
python3 src/main.py "/$REPO_NAME/"
