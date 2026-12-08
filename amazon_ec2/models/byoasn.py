from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state_byoasn import StateByoasnOrStr


class Byoasn(SdkBaseModel):
    asn: Optional[str] = Field(default=UNSET, alias="Asn")
    """A public 2-byte or 4-byte ASN."""

    ipam_id: Optional[str] = Field(default=UNSET, alias="IpamId")
    """An IPAM ID."""

    status_message: Optional[str] = Field(default=UNSET, alias="StatusMessage")
    """The status message."""

    state: Optional[StateByoasnOrStr] = Field(default=UNSET, alias="State")
    """The provisioning state of the BYOASN."""


class ByoasnDict(TypedDict):
    asn: NotRequired[str]
    ipam_id: NotRequired[str]
    status_message: NotRequired[str]
    state: NotRequired[StateByoasnOrStr]
