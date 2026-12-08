from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Ipv6CidrBlock(SdkBaseModel):
    ipv6_cidr_block: Optional[str] = Field(default=UNSET, alias="Ipv6CidrBlock")
    """The IPv6 CIDR block."""


class Ipv6CidrBlockDict(TypedDict):
    ipv6_cidr_block: NotRequired[str]
