from constants import *

	
lines = open(md_path, "r").readlines()
for i, line in enumerate(lines):
    if line.startswith("///"):
        lines[i] = open(os.path.join(base64_path, line.split()[-1] + base64_suffix), "r").read()
open(md_preview_path, "w").writelines(lines) 