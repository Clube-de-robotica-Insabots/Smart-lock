#!/bin/bash
cd "$(dirname "$0")"
mpremote cp main.py lock.py : + cp -r hardware : + reset