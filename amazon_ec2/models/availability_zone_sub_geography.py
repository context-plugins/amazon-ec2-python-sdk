from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AvailabilityZoneSubGeography(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the sub-geography, for example, Oregon."""


class AvailabilityZoneSubGeographyDict(TypedDict):
    name: NotRequired[str]
