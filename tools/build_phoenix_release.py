"""Build the shared Gen1/Gen2 ARM32 Phoenix profile from this source tree."""
import argparse
import os
from pathlib import Path
import re
import subprocess

root = Path(__file__).resolve().parents[1]
p = argparse.ArgumentParser()
p.add_argument('--zig', type=Path, required=True)
p.add_argument('--out', type=Path, required=True)
a = p.parse_args()
sources = re.search(r'set\(VIRGIN_SOURCES\s+(.*?)\n\)',
                    (root / 'CMakeLists.txt').read_text(), re.S).group(1).split()
a.out.parent.mkdir(parents=True, exist_ok=True)
env = dict(os.environ)
env['ZIG_GLOBAL_CACHE_DIR'] = str(root / 'build/phoenix-zig-global-cache')
env['ZIG_LOCAL_CACHE_DIR'] = str(root / 'build/phoenix-zig-local-cache')
subprocess.run([str(a.zig.resolve()), 'c++', '-target', 'arm-linux-musleabihf',
                '-mcpu=generic+v7a+vfp3d16', '-std=c++20', '-O3', '-DNDEBUG',
                '-DVIRGIN_PHOENIX=1', '-Wno-date-time', '-pthread', '-static',
                '-s', '-fno-rtti', *sources, '-o', str(a.out.resolve())],
               cwd=root, env=env, check=True)
