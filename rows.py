import pandas as pd
from collections import defaultdict

def _convert_string_to_series(series):
  list_series = list(series)
  result = []
  for el in list_series:
    if el not in ['t','e']:
      result.append(int(el))
    else:
      if el == 't':
        result.append(10)
      else:
          result.append(11)

  return result

df = pd.read_excel("C:/Users/User/OneDrive/Documentos/Python Scripts/Verticalizador/Twelve tone rows.xlsx", dtype={'Column2': 'str', 'Column5': 'str'})
df['Column2'] = df['Column2'].str.replace('\xa0', ' ', regex=False)
df['Column5'] = df['Column5'].str.replace('\xa0', ' ', regex=False)
df['Column2'] = df['Column2'].str.replace(' ', '', regex=False)

composer_positions = []


for i, composer in enumerate(df['Column5']):
    if composer != 'Composer: Composition' and type(composer) != float:
        composer_positions.append((i, composer))
    elif type(composer) == float:
        composer_positions.append((i, composer_positions[-1][1]))

used_rows = []
composer_rows = defaultdict(list)
for pair in composer_positions:
    pos = pair[0]
    comp = pair[1]
    series = _convert_string_to_series(df['Column2'][pos])
    if list(sorted(series)) == list(range(12)) and series not in used_rows:
        composer_rows[comp].append(series)