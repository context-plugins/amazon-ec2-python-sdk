from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InstanceIpv6Prefix(SdkBaseModel):
    ipv6_prefix: Optional[str] = Field(default=UNSET, alias="Ipv6Prefix")
    """One or more IPv6 prefixes assigned to the network interface."""


class InstanceIpv6PrefixDict(TypedDict):
    ipv6_prefix: NotRequired[str]
