from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AssignedPrivateIpAddress(SdkBaseModel):
    private_ip_address: Optional[str] = Field(default=UNSET, alias="PrivateIpAddress")
    """The private IP address assigned to the network interface."""


class AssignedPrivateIpAddressDict(TypedDict):
    private_ip_address: NotRequired[str]
