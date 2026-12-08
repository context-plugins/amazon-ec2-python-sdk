from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreationDateConditionRequest(SdkBaseModel):
    maximum_days_since_created: Optional[int] = Field(default=UNSET, alias="MaximumDaysSinceCreated")
    """The maximum number of days that have elapsed since the image was created. For example, a value of 300 allows
    images that were created within the last 300 days."""


class CreationDateConditionRequestDict(TypedDict):
    maximum_days_since_created: NotRequired[int]
