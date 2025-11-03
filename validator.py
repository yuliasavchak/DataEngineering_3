# validator.py
from typing import Dict, Tuple
from enums import ErrorType

class Validator:
    def __init__(self, min_value=-200, max_value=200):
        self.min_value = min_value
        self.max_value = max_value
        self.stats = {
            'received':0,
            'validated':0,
            'invalid':0,
            'duplicates':0
        }
        self.seen_ids = set()

    def validate(self, record: Dict) -> Tuple[bool, str]:
        self.stats['received'] +=1
        mid = record.get('message_id')
        if mid in self.seen_ids:
            self.stats['duplicates'] +=1
            return False, ErrorType.DUPLICATE.value
        self.seen_ids.add(mid)
        required_fields = ['message_id','sensor_id','sensor_type','value','timestamp']
        for f in required_fields:
            if f not in record:
                self.stats['invalid'] +=1
                return False, ErrorType.MISSING_FIELD.value
        # check value type and range
        try:
            v = float(record['value'])
        except:
            self.stats['invalid'] +=1
            return False, ErrorType.CORRUPT_VALUE.value
        if not (self.min_value <= v <= self.max_value):
            self.stats['invalid'] +=1
            return False, ErrorType.OUT_OF_RANGE.value
        self.stats['validated'] +=1
        return True, ''