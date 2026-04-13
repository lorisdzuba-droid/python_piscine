from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional


class space_station(BaseModel):
    station_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=1, max_length=50)
    crew_size: int = Field(gt=0, lt=21)
    power_level: float = Field(ge=0, le=100)
    oxygen_level: float = Field(ge=0, le=100)
    last_maintenance: datetime = Field(default=datetime.now())
    is_operational: bool = Field(default=True)
    notes: Optional[str] = Field(default=None, max_length=200)


def main():
    valid_spacestation = space_station(
        station_id="LGW125",
        name="Galaxy One",
        crew_size=20,
        power_level=100,
        oxygen_level=0,
        last_maintenance="2026-02-04"
    )
    print(f"""Space Station Data Validation
========================================
Valid station created:
ID: {valid_spacestation.station_id}
Name: {valid_spacestation.name}
Crew: {valid_spacestation.crew_size} people
Power: {valid_spacestation.power_level}%
Oxygen: {valid_spacestation.oxygen_level}%
Maintenance: {valid_spacestation.last_maintenance}
Status: {"Operational" if valid_spacestation.is_operational else "OFF"}
Note: {valid_spacestation.notes}""")
    try:
        inval_spst = space_station()
        inval_spst
    except Exception as e:
        print("""========================================
Expected validation error:\n""")
        print(e)


if __name__ == "__main__":
    main()
