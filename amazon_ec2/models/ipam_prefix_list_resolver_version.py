from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IpamPrefixListResolverVersion(SdkBaseModel):
    version: Optional[int] = Field(default=UNSET, alias="Version")
    """The version number of the IPAM prefix list resolver. Each version is a snapshot of what CIDRs matched your rules
    at that moment in time. The version number increments every time the CIDR list changes due to infrastructure
    changes."""


class IpamPrefixListResolverVersionDict(TypedDict):
    version: NotRequired[int]
