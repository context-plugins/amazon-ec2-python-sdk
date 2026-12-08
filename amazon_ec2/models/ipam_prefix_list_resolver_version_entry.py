from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IpamPrefixListResolverVersionEntry(SdkBaseModel):
    cidr: Optional[str] = Field(default=UNSET, alias="Cidr")
    """The CIDR block that was selected and synchronized in this resolver version."""


class IpamPrefixListResolverVersionEntryDict(TypedDict):
    cidr: NotRequired[str]
