python3 mkp.py && python3 arma.py && python3 ../kit/gen.py 2>&1|tail -1; node_modules/.bin/esbuild src.js --bundle --format=iife --outfile=b.js --log-level=error
