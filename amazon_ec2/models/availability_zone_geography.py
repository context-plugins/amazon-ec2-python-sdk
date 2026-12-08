from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AvailabilityZoneGeography(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the geography, for example, United States of America."""


class AvailabilityZoneGeographyDict(TypedDict):
    name: NotRequired[str]
