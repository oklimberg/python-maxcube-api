from dataclasses import dataclass
from typing import Tuple

MAX_CUBE = 0
MAX_THERMOSTAT = 1
MAX_THERMOSTAT_PLUS = 2
MAX_WALL_THERMOSTAT = 3
MAX_WINDOW_SHUTTER = 4
MAX_PUSH_BUTTON = 5

MAX_DEVICE_MODE_AUTOMATIC = 0
MAX_DEVICE_MODE_MANUAL = 1
MAX_DEVICE_MODE_VACATION = 2
MAX_DEVICE_MODE_BOOST = 3

MAX_DEVICE_BATTERY_OK = 0
MAX_DEVICE_BATTERY_LOW = 1
MAX_DEVICE_PANEL_UNLOCKED = 0
MAX_DEVICE_PANEL_LOCKED = 1
MAX_DEVICE_LINK_STATUS_OK = 0
MAX_DEVICE_LINK_STATUS_ERROR = 1
MAX_DEVICE_STATUS_NOT_INITIALIZED = 0
MAX_DEVICE_STATUS_INITIALIZED = 1
MAX_DEVICE_ERROR_NO = 0
MAX_DEVICE_ERROR_YES = 1

MODE_NAMES = {
    MAX_DEVICE_MODE_AUTOMATIC: "auto",
    MAX_DEVICE_MODE_MANUAL: "manual",
    MAX_DEVICE_MODE_VACATION: "away",
    MAX_DEVICE_MODE_BOOST: "boost",
}

@dataclass
class MaxDevice(object):
    type: int | None = None
    rf_address: str | None = None
    room_id: int | None = None
    name: str | None = None
    serial: str | None = None
    battery: int | None = None
    programme: dict[str, list[dict[str, int]]] | None = None

    def is_cube(self):
        return self.type == MAX_CUBE

    def is_thermostat(self):
        return self.type in (MAX_THERMOSTAT, MAX_THERMOSTAT_PLUS)

    def is_wallthermostat(self):
        return self.type == MAX_WALL_THERMOSTAT

    def is_windowshutter(self):
        return self.type == MAX_WINDOW_SHUTTER

    def is_room(self):
        return False

    def describe(self, kind: str, *args: Tuple[str]):
        state = "".join("," + s for s in args if s)
        if self.battery == MAX_DEVICE_BATTERY_LOW:
            state = ",LOW_BATT" + state
        return f"{kind} sn={self.serial},rf={self.rf_address},name={self.name}" + state

    def __str__(self):
        return self.describe(str(self.type))

    def to_dict(self):
        data = {}
        keys = [
            "type",
            "rf_address",
            "room_id",
            "name",
            "serial",
            "battery",
            "comfort_temperature",
            "eco_temperature",
            "max_temperature",
            "min_temperature",
            "window_open_temperature",
            "target_temperature",
            "actual_temperature",
            "temperature_offset",
            "window_open_duration"
            "boost_duration",
            "boost_value",
            "decalc_day",
            "decalc_time",
            "valve_position",
            "valve_max_position",
            "valve_offset",
            "mode",
            "programme",
        ]
        for key in keys:
            data[key] = getattr(self, key, None)
        data["rf_address"] = self.rf_address
        return data
