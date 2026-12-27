#!/bin/bash
cd /tmp/claude-0/s/179303607406/scratchpad
until grep -q "^LISTO $1 .*Peak" auto.log; do sleep 4; pgrep -f auto.sh >/dev/null || { echo MURIO; exit; }; done
./ver.sh $1 | grep -E "I:|Peak|dur|total"
