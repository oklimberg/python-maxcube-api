from dataclasses import dataclass

from maxcube.device import MaxDevice


@dataclass
class MaxWindowShutter(MaxDevice):
    is_open: bool = False
    initialized: bool | None = None

    def __str__(self):
        return self.describe("WINDOW", f"open={self.is_open}")
