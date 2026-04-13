from pydantic import model_validator, Field, BaseModel
from datetime import datetime
from enum import Enum
from typing import Optional


class ContactType(str, Enum):
    RADIO = "radio"
    VISUAL = "visual"
    PHYSICAL = "physical"
    TELEPATHIC = "telepathic"


class AlienContact(BaseModel):
    contact_id: str = Field(min_length=5, max_length=15)
    timestamp: datetime
    location: str = Field(min_length=3, max_length=100)
    contact_type: ContactType
    signal_strength: float = Field(le=10, ge=0)
    duration_minutes: int = Field(gt=0, lt=1441)
    witness_count: int = Field(gt=0, lt=101)
    message_received: Optional[str] = Field(default=None, max_length=500)
    is_verified: bool = Field(default=False)

    @model_validator(mode='after')
    def validate_class(self):
        try:
            if self.contact_id[0] != "A" or self.contact_id[1] != "C":
                raise ValueError("AC not in id")
            if self.contact_type == "physical":
                if self.is_verified is False:
                    raise ValueError("Physical contact not verified")
            if self.contact_type == "telepathic":
                if self.witness_count < 3:
                    raise ValueError("Telepathic \
contact with less then 3 witnesses")
            if self.signal_strength > 7.0:
                if self.message_received is None or\
                   self.message_received == "":
                    raise ValueError("Strong signal with no messages")
            return self
        except Exception as e:
            print("""\n======================================
Expected validation error:""")
            print(e)
            return self


def main():
    acv = AlienContact(
        contact_id="AC7140",
        timestamp="2000-12-12",
        location="Brussels",
        contact_type="telepathic",
        signal_strength=7.2,
        duration_minutes=1440,
        witness_count=3,
        message_received="Hello",
    )
    print(f"""Alien Contact Log Validation
======================================
Valid contact report:
ID: {acv.contact_id}
Type: {acv.contact_type}
Location: {acv.location}
Signal: {acv.signal_strength}/10
Duration: {acv.duration_minutes} minutes
Witnesses: {acv.witness_count}
Message: {acv.message_received}""")

    print("\nInvalide alien contact log validation")
    print(40*"=")
    try:
        acnv = AlienContact(
            contact_id="AC7140",
            timestamp="2000-12-12",
            location="Brussels",
            contact_type="telepathic",
            signal_strength=7.2,
            duration_minutes=1440,
            witness_count=4,
            message_received=None,
        )
        acnv
    except Exception as e:
        print(e)


if __name__ == "__main__":
    main()
