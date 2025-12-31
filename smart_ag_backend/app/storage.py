from typing import List
from datetime import datetime
from .schemas import SensorData, SensorResponse


class InMemoryStorage:
    def __init__(self):
        self._data: List[SensorResponse] = []
        self._next_id = 1

    def add(self, sensor: SensorData) -> SensorResponse:
        record = SensorResponse(**sensor.dict(), id=self._next_id, timestamp=datetime.utcnow())
        # Insert at front so most recent is index 0
        self._data.insert(0, record)
        self._next_id += 1
        return record

    def get_all(self, limit: int = 100) -> List[SensorResponse]:
        return self._data[:limit]

    def get_latest(self):
        return self._data[0] if self._data else None


# single global storage instance used by the app
storage = InMemoryStorage()


def add_sensor(sensor: SensorData) -> SensorResponse:
    return storage.add(sensor)
