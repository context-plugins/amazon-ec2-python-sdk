from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeprecationTimeConditionRequest(SdkBaseModel):
    maximum_days_since_deprecated: Optional[int] = Field(default=UNSET, alias="MaximumDaysSinceDeprecated")
    """The maximum number of days that have elapsed since the image was deprecated. Set to 0 to exclude all deprecated
    images."""


class DeprecationTimeConditionRequestDict(TypedDict):
    maximum_days_since_deprecated: NotRequired[int]
