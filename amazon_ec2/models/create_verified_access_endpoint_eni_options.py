from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .create_verified_access_endpoint_port_range import (
    CreateVerifiedAccessEndpointPortRange,
    CreateVerifiedAccessEndpointPortRangeDict,
)
from .enums.protocol_variant_erathj import ProtocolVariantErathjOrStr


class CreateVerifiedAccessEndpointEniOptions(SdkBaseModel):
    network_interface_id: Optional[str] = Field(default=UNSET, alias="NetworkInterfaceId")
    """The ID of the network interface."""

    protocol: Optional[ProtocolVariantErathjOrStr] = Field(default=UNSET, alias="Protocol")
    """The IP protocol."""

    port: Optional[int] = Field(default=UNSET, alias="Port")
    """The IP port number."""

    port_ranges: Optional[list[CreateVerifiedAccessEndpointPortRange]] = Field(default=UNSET, alias="PortRanges")
    """The port ranges."""


class CreateVerifiedAccessEndpointEniOptionsDict(TypedDict):
    network_interface_id: NotRequired[str]
    protocol: NotRequired[ProtocolVariantErathjOrStr]
    port: NotRequired[int]
    port_ranges: NotRequired[list[CreateVerifiedAccessEndpointPortRangeDict]]
