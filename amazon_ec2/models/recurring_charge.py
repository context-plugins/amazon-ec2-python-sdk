from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.frequency import FrequencyOrStr


class RecurringCharge(SdkBaseModel):
    amount: Optional[float] = Field(default=UNSET, alias="Amount")
    """The amount of the recurring charge."""

    frequency: Optional[FrequencyOrStr] = Field(default=UNSET, alias="Frequency")
    """The frequency of the recurring charge."""


class RecurringChargeDict(TypedDict):
    amount: NotRequired[float]
    frequency: NotRequired[FrequencyOrStr]
