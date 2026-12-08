from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class InstanceSecondaryInterfacePrivateIpAddressRequest(SdkBaseModel):
    private_ip_address: str = Field(alias="PrivateIpAddress")
    """The private IPv4 address."""


class InstanceSecondaryInterfacePrivateIpAddressRequestDict(TypedDict):
    private_ip_address: str
