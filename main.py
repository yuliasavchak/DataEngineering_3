import time
import os
from generator import FaultyGenerator
from validator import Validator
from processor import Processor
from utils import print_record, logger

sensors = ['sensor1', 'sensor2', 'sensor3']

# --- Імена вихідних файлів ---
processed_file = 'processed.jsonl'
dlq_file = 'dlq.jsonl'

# --- ОЧИЩЕННЯ ФАЙЛІВ ПЕРЕД ЗАПУСКОМ ---
for f in [processed_file, dlq_file]:
    if os.path.exists(f):
        open(f, 'w').close()
        logger.info(f'Файл {f} очищено перед новим запуском.')

# --- GENERATOR ---
gen = FaultyGenerator(sensors, error_rate=0.2, duplicate_rate=0.1)

# --- VALIDATOR ---
validator = Validator(min_value=-100, max_value=100)

# --- PROCESSOR ---
processor = Processor(max_retries=3, processed_file=processed_file, dlq_file=dlq_file)

start_time = time.time()

index = 1
for rec in gen.stream(count=50):
    valid, reason = validator.validate(rec)
    if valid:
        processor.process_record(rec)
        print_record(rec, index)
        index += 1
    else:
        processor._write_dlq(rec, reason)

end_time = time.time()

# --- SUMMARY ---
total = validator.stats['received']
valid_count = validator.stats['validated']
duplicates = validator.stats['duplicates']
invalid = validator.stats['invalid']

logger.info('--- RUN SUMMARY ---')
logger.info(f'Total records generated: {total}')
logger.info(f'Valid records processed: {valid_count}')
logger.info(f'Duplicates: {duplicates}')
logger.info(f'Invalid: {invalid}')
logger.info(f'Time taken: {end_time - start_time:.3f}s')
logger.info(f'Throughput: {valid_count / (end_time - start_time):.2f} records/sec')
logger.info(f'Processed records saved in {processed_file}')
logger.info(f'DLQ records saved in {dlq_file}')
