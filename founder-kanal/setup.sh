#!/bin/bash
pip install --break-system-packages -q numpy scipy playwright faster-whisper
[ -e /usr/bin/google-chrome ] || [ -e /usr/bin/chromium ] || python3 -m playwright install chromium
