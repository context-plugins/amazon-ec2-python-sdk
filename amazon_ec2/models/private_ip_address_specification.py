from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PrivateIpAddressSpecification(SdkBaseModel):
    primary: Optional[bool] = Field(default=UNSET, alias="Primary")
    """Indicates whether the private IPv4 address is the primary private IPv4 address. Only one IPv4 address can be
    designated as primary."""

    private_ip_address: Optional[str] = Field(default=UNSET, alias="PrivateIpAddress")
    """The private IPv4 address."""


class PrivateIpAddressSpecificationDict(TypedDict):
    primary: NotRequired[bool]
    private_ip_address: NotRequired[str]
