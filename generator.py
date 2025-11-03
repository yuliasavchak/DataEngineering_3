import random
import uuid
import time
from typing import List, Dict, Generator
from enums import SensorType, ErrorType

class FaultyGenerator:
    def __init__(self, sensors: List[str], error_rate: float = 0.2, duplicate_rate: float = 0.1, seed: int = 42):
        self.sensors = sensors
        self.error_rate = error_rate
        self.duplicate_rate = duplicate_rate
        random.seed(seed)

    def _basic_record(self) -> Dict:
        return {
            'message_id': str(uuid.uuid4()),
            'sensor_id': random.choice(self.sensors),
            'sensor_type': random.choice(list(SensorType)).value,
            'timestamp': time.time(),
            'value': round(random.uniform(-100, 100), 2),
            'meta': {}
        }

    def _inject_error(self, record: Dict) -> Dict:
        error_type = random.choice(list(ErrorType))
        record = record.copy()
        record['meta']['error_type'] = error_type.value
        if error_type == ErrorType.MISSING_FIELD:
            record.pop(random.choice(['value','sensor_id']), None)
        elif error_type == ErrorType.OUT_OF_RANGE:
            record['value'] = 1000.0
        elif error_type == ErrorType.CORRUPT_VALUE:
            record['value'] = 'NaN'
        return record

    def stream(self, count: int = 50) -> Generator[Dict, None, None]:
        buffer = []
        for _ in range(count):
            rec = self._basic_record()
            # inject error randomly
            if random.random() < self.error_rate:
                rec = self._inject_error(rec)
            # duplicate randomly
            if random.random() < self.duplicate_rate:
                buffer.append(rec.copy())
            # yield main record
            yield rec
            # yield from buffer if exists
            if buffer:
                yield buffer.pop(0)