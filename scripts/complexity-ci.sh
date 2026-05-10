#!/usr/bin/env bash

./scripts/complexity.py -o build/complexity.csv && ./scripts/complexity-warn.py -c build/complexity.csv