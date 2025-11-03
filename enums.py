from enum import Enum

class SensorType(Enum):
    TEMPERATURE = 'temperature'
    PRESSURE = 'pressure'
    HUMIDITY = 'humidity'

class ErrorType(Enum):
    MISSING_FIELD = 'missing_field'
    OUT_OF_RANGE = 'out_of_range'
    CORRUPT_VALUE = 'corrupt_value'
    DUPLICATE = 'duplicate'