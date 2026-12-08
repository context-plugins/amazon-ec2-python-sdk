from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter_port_range import FilterPortRange, FilterPortRangeDict


class PathFilter(SdkBaseModel):
    source_address: Optional[str] = Field(default=UNSET, alias="SourceAddress")
    """The source IPv4 address."""

    source_port_range: Optional[FilterPortRange] = Field(default=UNSET, alias="SourcePortRange")
    destination_address: Optional[str] = Field(default=UNSET, alias="DestinationAddress")
    """The destination IPv4 address."""

    destination_port_range: Optional[FilterPortRange] = Field(default=UNSET, alias="DestinationPortRange")


class PathFilterDict(TypedDict):
    source_address: NotRequired[str]
    source_port_range: NotRequired[FilterPortRangeDict]
    destination_address: NotRequired[str]
    destination_port_range: NotRequired[FilterPortRangeDict]
