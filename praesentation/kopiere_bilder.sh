#!/bin/sh
# Kopiert die aktuellen Abbildungen aus ergebnisse/ und die Notebook-Screenshots in die Präsentation.
cd "$(dirname "$0")" && mkdir -p public/bilder && cp ../ergebnisse/*.png ../ausarbeitung/screenshots/*.png public/bilder/
