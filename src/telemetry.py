"""AlphaCraft-Team — Lightweight robotics telemetry starter."""

from dataclasses import dataclass
from datetime import datetime, timezone


@dataclass(frozen=True)
class RobotStatus:
    unit_id: str
    battery_voltage: float
    cpu_temp_c: float
    mode: str
    timestamp_utc: str


def read_diagnostics(unit_id: str = "AC-01") -> RobotStatus:
    return RobotStatus(
        unit_id=unit_id,
        battery_voltage=12.4,
        cpu_temp_c=41.2,
        mode="STANDBY",
        timestamp_utc=datetime.now(timezone.utc).isoformat(),
    )


if __name__ == "__main__":
    s = read_diagnostics()
    print(f"[AlphaCraft] {s.unit_id} | {s.mode} | {s.battery_voltage}V")
