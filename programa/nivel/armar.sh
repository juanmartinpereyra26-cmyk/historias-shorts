cat ayuda0.js ay3.js > ayuda.js
for f in ens mk mkcues arma; do /usr/bin/python3 $f.py 2>&1 | cut -c1-200 | grep -v "^$" | tail -5; done
