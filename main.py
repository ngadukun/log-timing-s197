import sys,re
s=sum(map(float,re.findall(r'took=\s*(-?\d*\.?\d+)\s*ms',sys.stdin.read())))
print(f'{s+0:.10f}'.rstrip('0').rstrip('.'))