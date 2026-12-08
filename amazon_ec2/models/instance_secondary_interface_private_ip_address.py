from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InstanceSecondaryInterfacePrivateIpAddress(SdkBaseModel):
    private_ip_address: Optional[str] = Field(default=UNSET, alias="PrivateIpAddress")
    """The private IPv4 address."""


class InstanceSecondaryInterfacePrivateIpAddressDict(TypedDict):
    private_ip_address: NotRequired[str]
