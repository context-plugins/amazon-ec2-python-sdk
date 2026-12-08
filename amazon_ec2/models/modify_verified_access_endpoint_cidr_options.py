from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .modify_verified_access_endpoint_port_range import (
    ModifyVerifiedAccessEndpointPortRange,
    ModifyVerifiedAccessEndpointPortRangeDict,
)


class ModifyVerifiedAccessEndpointCidrOptions(SdkBaseModel):
    port_ranges: Optional[list[ModifyVerifiedAccessEndpointPortRange]] = Field(default=UNSET, alias="PortRanges")
    """The port ranges."""


class ModifyVerifiedAccessEndpointCidrOptionsDict(TypedDict):
    port_ranges: NotRequired[list[ModifyVerifiedAccessEndpointPortRangeDict]]
