from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ScheduledInstancesPrivateIpAddressConfig(SdkBaseModel):
    primary: Optional[bool] = Field(default=UNSET, alias="Primary")
    """Indicates whether this is a primary IPv4 address. Otherwise, this is a secondary IPv4 address."""

    private_ip_address: Optional[str] = Field(default=UNSET, alias="PrivateIpAddress")
    """The IPv4 address."""


class ScheduledInstancesPrivateIpAddressConfigDict(TypedDict):
    primary: NotRequired[bool]
    private_ip_address: NotRequired[str]
