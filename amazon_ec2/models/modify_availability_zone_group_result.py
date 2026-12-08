from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ModifyAvailabilityZoneGroupResult(SdkBaseModel):
    return_: Optional[bool] = Field(default=UNSET, alias="Return")
    """Is true if the request succeeds, and an error otherwise."""


class ModifyAvailabilityZoneGroupResultDict(TypedDict):
    return_: NotRequired[bool]
