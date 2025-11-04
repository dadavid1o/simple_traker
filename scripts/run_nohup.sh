#!/bin/bash

source .venv/bin/activate

nohup python -m simple_tracker.main > nohup.out 2>&1 &