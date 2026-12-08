from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Ipv4PrefixSpecificationRequest(SdkBaseModel):
    ipv4_prefix: Optional[str] = Field(default=UNSET, alias="Ipv4Prefix")
    """The IPv4 prefix. For information, see Assigning prefixes to network interfaces in the Amazon EC2 User Guide."""


class Ipv4PrefixSpecificationRequestDict(TypedDict):
    ipv4_prefix: NotRequired[str]
