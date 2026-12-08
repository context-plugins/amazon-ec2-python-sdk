from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeprecationTimeCondition(SdkBaseModel):
    maximum_days_since_deprecated: Optional[int] = Field(default=UNSET, alias="MaximumDaysSinceDeprecated")
    """The maximum number of days that have elapsed since the image was deprecated. When set to 0, no deprecated images
    are allowed."""


class DeprecationTimeConditionDict(TypedDict):
    maximum_days_since_deprecated: NotRequired[int]
