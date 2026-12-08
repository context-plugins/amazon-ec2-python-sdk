from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.protocol_variant_erathj import ProtocolVariantErathjOrStr
from .modify_verified_access_endpoint_port_range import (
    ModifyVerifiedAccessEndpointPortRange,
    ModifyVerifiedAccessEndpointPortRangeDict,
)


class ModifyVerifiedAccessEndpointEniOptions(SdkBaseModel):
    protocol: Optional[ProtocolVariantErathjOrStr] = Field(default=UNSET, alias="Protocol")
    """The IP protocol."""

    port: Optional[int] = Field(default=UNSET, alias="Port")
    """The IP port number."""

    port_ranges: Optional[list[ModifyVerifiedAccessEndpointPortRange]] = Field(default=UNSET, alias="PortRanges")
    """The port ranges."""


class ModifyVerifiedAccessEndpointEniOptionsDict(TypedDict):
    protocol: NotRequired[ProtocolVariantErathjOrStr]
    port: NotRequired[int]
    port_ranges: NotRequired[list[ModifyVerifiedAccessEndpointPortRangeDict]]
