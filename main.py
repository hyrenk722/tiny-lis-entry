import os, bisect
os.makedirs(os.environ.get('MAKEFUN_OUTPUT_DIR', '/output'), 511, 1)
for file in os.listdir (os.environ.get('MAKEFUN_INPUT_DIR', '/input')):
  if file.endswith('.in'):
    line = map(int, open(os.environ.get('MAKEFUN_INPUT_DIR', '/input') + '/' + file).read().split())
    file = open(os.environ.get('MAKEFUN_OUTPUT_DIR', '/output') + '/' + file[:-2] + 'out', 'w')
    for number in range(next(line)):
      rows = []
      for number in range(next(line)):
        value = next(line)
        rows[ bisect.bisect_left(rows, value): bisect.bisect_left(rows, value) + 1] = value,
      print(len(rows), file = file)