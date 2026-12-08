from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SubnetIpPrefixes(SdkBaseModel):
    subnet_id: Optional[str] = Field(default=UNSET, alias="SubnetId")
    """ID of the subnet."""

    ip_prefixes: Optional[list[str]] = Field(default=UNSET, alias="IpPrefixes")
    """Array of SubnetIpPrefixes objects."""


class SubnetIpPrefixesDict(TypedDict):
    subnet_id: NotRequired[str]
    ip_prefixes: NotRequired[list[str]]
