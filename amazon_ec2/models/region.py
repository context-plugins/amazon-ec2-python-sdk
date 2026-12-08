from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .region_geography import RegionGeography, RegionGeographyDict


class Region(SdkBaseModel):
    opt_in_status: Optional[str] = Field(default=UNSET, alias="OptInStatus")
    """The Region opt-in status. The possible values are opt-in-not-required, opted-in, and not-opted-in."""

    geography: Optional[list[RegionGeography]] = Field(default=UNSET, alias="Geography")
    """The geography information for the Region. The geography is returned as a list."""

    region_name: Optional[str] = Field(default=UNSET, alias="RegionName")
    """The name of the Region."""

    endpoint: Optional[str] = Field(default=UNSET, alias="Endpoint")
    """The Region service endpoint."""


class RegionDict(TypedDict):
    opt_in_status: NotRequired[str]
    geography: NotRequired[list[RegionGeographyDict]]
    region_name: NotRequired[str]
    endpoint: NotRequired[str]
