# python3 ../kit/gen.py  (desde la carpeta del video): une motor + kit/extra.js + escenas.js + planos.js y compila
import os,subprocess
r=lambda f:open(f).read() if os.path.exists(f) else ''
open('src.js','w').write('\n'.join([r('../kit/A.js'),r('../kit/extra.js'),r('escenas.js'),r('planos.js'),r('../kit/B.js')]))
subprocess.run(['node_modules/.bin/esbuild','src.js','--bundle','--format=iife','--outfile=b.js','--log-level=error'],check=True)
