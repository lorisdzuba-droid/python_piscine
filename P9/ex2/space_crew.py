from pydantic import BaseModel, model_validator, Field
from enum import Enum
from datetime import datetime


class Rank(str, Enum):
    CADET = 'cadet'
    OFFICER = "officer"
    LIEUTENANT = "lieutenant"
    CAPITAIN = "capitain"
    COMMANDER = "commander"


class CrewMember(BaseModel):
    member_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=2, max_length=50)
    rank: Rank
    age: int = Field(gt=17, lt=81)
    specialization: str = Field(min_length=3, max_length=30)
    years_experience: int = Field(gt=-1, lt=51)
    is_active: bool = Field(True)


class SpaceMission(BaseModel):
    mission_id: str = Field(max_length=15, min_length=5)
    mission_name: str = Field(max_length=100, min_length=3)
    destination: str = Field(max_length=50, min_length=3)
    launch_date: datetime
    duration_days: int = Field(gt=0, lt=3651)
    crew: list[CrewMember] = Field(max_length=12, min_length=1)
    mission_status: str = Field("planned")
    budget_millions: float = Field(ge=1, le=10000)

    @model_validator(mode='after')
    def mission_validation(self):
        try:
            if self.mission_id[0] != "M":
                raise ValueError("Mission ID must start with 'M'")
            has_commander_capitain = any(crew.rank in [Rank.COMMANDER,
                                         Rank.CAPITAIN] for crew in self.crew)
            if not has_commander_capitain:
                raise ValueError("Must have at least \
one Commander or Capitain")
            if self.duration_days > 365:
                experienced = 0
                total = 0
                for crew in self.crew:
                    total += 1
                    if crew.years_experience > 4:
                        experienced += 1
                if experienced < (total / 2):
                    raise ValueError("Long missions (> 365 days) need \
half experienced crew (5+ years)")
            for crew in self.crew:
                if crew.is_active is False:
                    raise ValueError("All crew members must be active")
            return self
        except Exception as e:
            print(e)
            return self


def main():
    try:
        sarah_connor = CrewMember(
            member_id="SC001",
            name="Sarah Connor",
            rank=Rank.COMMANDER,
            age=35,
            specialization="Tactical Operations",
            years_experience=12,
            is_active=True
        )

        john_connor = CrewMember(
            member_id="JC002",
            name="John Connor",
            rank=Rank.CAPITAIN,
            age=28,
            specialization="Cybernetics",
            years_experience=8,
            is_active=True
        )

        kyle_reese = CrewMember(
            member_id="KR003",
            name="Kyle Reese",
            rank=Rank.LIEUTENANT,
            age=32,
            specialization="Infiltration",
            years_experience=6,
            is_active=True
        )

        grace = CrewMember(
            member_id="GR004",
            name="Grace",
            rank=Rank.OFFICER,
            age=29,
            specialization="Augmented Combat",
            years_experience=5,
            is_active=True
        )

        terminator_mission = SpaceMission(
            mission_id="M2024-T800",
            mission_name="Operation Judgment Day",
            destination="Skynet Central",
            launch_date=datetime(2024, 6, 15, 14, 30, 0),
            duration_days=400,
            crew=[sarah_connor, john_connor, kyle_reese, grace],
            mission_status="planned",
            budget_millions=8500.5
        )
        print("\nSpace Mission Crew Validation")
        print(30*"=")
        print(f"Mission ID: {terminator_mission.mission_id}")
        print(f"Mission Name: {terminator_mission.mission_name}")
        print(f"Destination: {terminator_mission.destination}")
        print(f"Duration: {terminator_mission.duration_days} days")
        print(f"Budget: ${terminator_mission.budget_millions} million")
        print(f"\nCrew Members ({len(terminator_mission.crew)} total):")

        for crew_member in terminator_mission.crew:
            print(f"  - {crew_member.name} ({crew_member.rank.value}), "
                  f"{crew_member.years_experience} years experience"
                  f" - {crew_member.specialization}")

        sarah_connor = CrewMember(
            member_id="SC001",
            name="Sarah Connor",
            rank=Rank.CAPITAIN,
            age=35,
            specialization="Tactical Operations",
            years_experience=1,
            is_active=False
        )
        print(40*"=", end="\n\n")
        print("Expected validation error:")

        terminator_mission = SpaceMission(
            mission_id="M2024-T800",
            mission_name="Operation Judgment Day",
            destination="Skynet Central",
            launch_date=datetime(2024, 6, 15, 14, 30, 0),
            duration_days=365,
            crew=[sarah_connor, john_connor, kyle_reese, grace],
            mission_status="planned",
            budget_millions=8500.5
        )

    except Exception as e:
        print(f"Error creating mission: {e}")


if __name__ == "__main__":
    main()
