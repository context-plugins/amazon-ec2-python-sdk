from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RegionGeography(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the geography, for example, United States of America."""


class RegionGeographyDict(TypedDict):
    name: NotRequired[str]
