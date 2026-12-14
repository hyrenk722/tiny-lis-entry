import os, bisect
os.makedirs(os.environ.get('MAKEFUN_OUTPUT_DIR', '/output'), exist_ok=1)
for name in os.listdir(os.environ.get('MAKEFUN_INPUT_DIR', '/input')):
  if name.endswith('.in'):
    text = map(int, open(os.environ.get('MAKEFUN_INPUT_DIR', '/input') + '/' + name).read().split())
    with open(os.environ.get('MAKEFUN_OUTPUT_DIR', '/output') + '/' + name[:-2] + 'out', 'w') as handle:
      for value in range(next(text)):
        rows = []
        for value in range(next(text)):
          value = next(text)
          rows[bisect.bisect_left(rows, value):bisect.bisect_left(rows, value) + 1] = [value]
        print(len(rows), file=handle)