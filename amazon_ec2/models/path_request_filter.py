from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .request_filter_port_range import RequestFilterPortRange, RequestFilterPortRangeDict


class PathRequestFilter(SdkBaseModel):
    source_address: Optional[str] = Field(default=UNSET, alias="SourceAddress")
    """The source IPv4 address."""

    source_port_range: Optional[RequestFilterPortRange] = Field(default=UNSET, alias="SourcePortRange")
    destination_address: Optional[str] = Field(default=UNSET, alias="DestinationAddress")
    """The destination IPv4 address."""

    destination_port_range: Optional[RequestFilterPortRange] = Field(default=UNSET, alias="DestinationPortRange")


class PathRequestFilterDict(TypedDict):
    source_address: NotRequired[str]
    source_port_range: NotRequired[RequestFilterPortRangeDict]
    destination_address: NotRequired[str]
    destination_port_range: NotRequired[RequestFilterPortRangeDict]
