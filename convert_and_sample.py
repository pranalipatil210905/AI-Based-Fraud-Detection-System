import os
import sys
import subprocess
import json

csv_path = os.path.join('datasets', 'creditcard.csv')
parquet_path = os.path.join('datasets', 'creditcard.parquet')
sample_path = os.path.join('datasets', 'creditcard_sample_10pct.csv')

out = {}
if not os.path.exists(csv_path):
    print(json.dumps({'error': f'file not found: {csv_path}'}))
    sys.exit(1)

size_bytes = os.path.getsize(csv_path)
out['original_size_bytes'] = size_bytes
out['original_size_mb'] = round(size_bytes/1024/1024, 2)

# Count rows (subtract header)
with open(csv_path, 'rb') as f:
    row_count = sum(1 for _ in f) - 1
out['original_rows'] = row_count

# Load pandas
try:
    import pandas as pd
except Exception as e:
    print(json.dumps({'error': 'pandas not available', 'details': str(e)}))
    raise

# Ensure pyarrow is available for parquet
use_engine = None
try:
    import pyarrow
    use_engine = 'pyarrow'
except Exception:
    try:
        subprocess.check_call([sys.executable, '-m', 'pip', 'install', '--quiet', 'pyarrow'])
        import pyarrow
        use_engine = 'pyarrow'
    except Exception as e:
        use_engine = None
        out['pyarrow_install_error'] = str(e)

# Read CSV
print('Reading CSV...')
df = pd.read_csv(csv_path)

if use_engine:
    try:
        df.to_parquet(parquet_path, compression='snappy', index=False)
        out['parquet_created'] = True
    except Exception as e:
        out['parquet_created'] = False
        out['parquet_error'] = str(e)
else:
    gz_path = os.path.join('datasets', 'creditcard.csv.gz')
    df.to_csv(gz_path, index=False, compression='gzip')
    out['parquet_created'] = False
    out['gz_created'] = True
    out['gz_path'] = gz_path

# Create stratified 10% sample (preserve class balance)
if 'Class' in df.columns:
    frac = 0.1
    sample = df.groupby('Class', group_keys=False).apply(lambda x: x.sample(frac=frac, random_state=1))
else:
    sample = df.sample(frac=0.1, random_state=1)

sample.to_csv(sample_path, index=False)

# sizes
if os.path.exists(parquet_path):
    out['parquet_size_bytes'] = os.path.getsize(parquet_path)
    out['parquet_size_mb'] = round(out['parquet_size_bytes']/1024/1024, 2)
if os.path.exists(sample_path):
    out['sample_size_bytes'] = os.path.getsize(sample_path)
    out['sample_size_mb'] = round(out['sample_size_bytes']/1024/1024, 2)
    out['sample_rows'] = len(sample)

print(json.dumps(out))
