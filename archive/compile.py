import subprocess
subprocess.run(['pandoc','gamma-ii-fourfold.md','--from','markdown+tex_math_dollars','--standalone','-t','latex','-o','gamma-ii-fourfold.tex'],check=True)
subprocess.run(['tectonic','--keep-logs','gamma-ii-fourfold.tex'],check=True)
