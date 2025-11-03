# processor.py
import json
import time
from typing import Dict, List

class Processor:
    def __init__(self, max_retries=3, processed_file='processed.jsonl', dlq_file='dlq.jsonl'):
        self.max_retries = max_retries
        self.processed_file = processed_file
        self.dlq_file = dlq_file
        self.processed_records: List[Dict] = []
        self.dlq_records: List[Dict] = []

    def process_record(self, record: Dict) -> None:
        attempt = 0
        while attempt < self.max_retries:
            try:
                # simulate processing
                processed = record.copy()
                processed['sensor_type'] = processed.get('sensor_type','unknown')
                processed['processed_at'] = time.time()
                self._write_processed(processed)
                return
            except Exception as e:
                attempt +=1
                time.sleep(0.01)
        # if all retries fail
        self._write_dlq(record, 'max_retries_exceeded')

    def _write_processed(self, record: Dict):
        self.processed_records.append(record)
        with open(self.processed_file,'a') as f:
            f.write(json.dumps(record)+'\n')

    def _write_dlq(self, record: Dict, reason: str):
        record_copy = record.copy()
        record_copy['dlq_reason'] = reason
        self.dlq_records.append(record_copy)
        with open(self.dlq_file,'a') as f:
            f.write(json.dumps(record_copy)+'\n')