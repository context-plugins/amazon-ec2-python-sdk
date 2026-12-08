from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InstanceIpv4Prefix(SdkBaseModel):
    ipv4_prefix: Optional[str] = Field(default=UNSET, alias="Ipv4Prefix")
    """One or more IPv4 prefixes assigned to the network interface."""


class InstanceIpv4PrefixDict(TypedDict):
    ipv4_prefix: NotRequired[str]
