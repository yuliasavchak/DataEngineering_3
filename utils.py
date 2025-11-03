# utils.py
import logging
import json
from typing import Dict

logging.basicConfig(level=logging.INFO, format='%(asctime)s %(levelname)s: %(message)s')
logger = logging.getLogger('pipeline_logger')

def print_record(record: Dict, index: int):
    print(f"Запис {index}:")
    for k,v in record.items():
        print(f"  {k}: {v}")
    print('Оброблено\n')

def save_records_to_file(records, filename):
    with open(filename,'w') as f:
        for r in records:
            f.write(json.dumps(r)+'\n')