from dataclasses import dataclass, field
from datetime import datetime

from maxcube.device import MODE_NAMES, MaxDevice

PROG_DAYS = [
    "monday",
    "tuesday",
    "wednesday",
    "thursday",
    "friday",
    "saturday",
    "sunday",
]


@dataclass
class MaxWallThermostat(MaxDevice):
    comfort_temperature: float | None = None
    eco_temperature: float | None = None
    max_temperature: float | None = None
    min_temperature: float | None = None
    target_temperature: float | None = None
    actual_temperature: float | None = None
    mode: int | None = None
    programme: dict | None = field(default_factory=dict)
        
    def __str__(self):
        return self.describe(
            "WALLTHERMO",
            f"mode={MODE_NAMES.get(self.mode, str(self.mode))}",
            f"actual={self.actual_temperature}",
            f"target={self.target_temperature}",
            f"eco={self.eco_temperature}",
            f"comfort={self.comfort_temperature}",
            f"range=[{self.min_temperature},{self.max_temperature}]",
        )

    def get_programmed_temp_at(self, dt: datetime=datetime.now()):
        """Retrieve the programmed temperature at the given instant."""
        weekday = PROG_DAYS[dt.weekday()]
        time = f"{dt.hour:02}:{dt.minute:02}"
        for point in self.programme.get(weekday, []):
            if time < point["until"]:
                return point["temp"]
        return None

    def get_current_temp_in_auto_mode(self):
        """DEPRECATED: use get_programmed_temp_at instead."""
        return self.get_programmed_temp_at(datetime.now())
