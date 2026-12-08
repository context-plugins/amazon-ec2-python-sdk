from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PlacementResponse(SdkBaseModel):
    group_name: Optional[str] = Field(default=UNSET, alias="GroupName")
    """The name of the placement group that the instance is in."""


class PlacementResponseDict(TypedDict):
    group_name: NotRequired[str]
