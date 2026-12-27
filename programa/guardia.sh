#!/bin/bash
# guardia.sh : relanza la voz si se cae (nunca durante un render)
cd /tmp/claude-0/s/179303607406/scratchpad
while pgrep -f auto.sh >/dev/null || pgrep -f regra.sh >/dev/null; do
  if ! pgrep -f voz/cola.py >/dev/null && ! pgrep -f run_full.sh >/dev/null; then
    echo "RELANZO voz $(date -u +%T)" >> guardia.log; setsid nohup voz/env/bin/python voz/cola.py >> voz/cola.log 2>&1 </dev/null &
  fi; sleep 10; done
