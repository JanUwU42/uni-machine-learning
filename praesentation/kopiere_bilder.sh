#!/bin/sh
# Kopiert die aktuellen Abbildungen aus ergebnisse/ in die Präsentation.
cd "$(dirname "$0")" && mkdir -p public/bilder && cp ../ergebnisse/*.png public/bilder/
