from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .port_range import PortRange, PortRangeDict


class AnalysisPacketHeader(SdkBaseModel):
    destination_addresses: Optional[list[str]] = Field(default=UNSET, alias="DestinationAddresses")
    """The destination addresses."""

    destination_port_ranges: Optional[list[PortRange]] = Field(default=UNSET, alias="DestinationPortRanges")
    """The destination port ranges."""

    protocol: Optional[str] = Field(default=UNSET, alias="Protocol")
    """The protocol."""

    source_addresses: Optional[list[str]] = Field(default=UNSET, alias="SourceAddresses")
    """The source addresses."""

    source_port_ranges: Optional[list[PortRange]] = Field(default=UNSET, alias="SourcePortRanges")
    """The source port ranges."""


class AnalysisPacketHeaderDict(TypedDict):
    destination_addresses: NotRequired[list[str]]
    destination_port_ranges: NotRequired[list[PortRangeDict]]
    protocol: NotRequired[str]
    source_addresses: NotRequired[list[str]]
    source_port_ranges: NotRequired[list[PortRangeDict]]
