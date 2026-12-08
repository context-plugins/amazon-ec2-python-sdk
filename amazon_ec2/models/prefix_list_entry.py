from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PrefixListEntry(SdkBaseModel):
    cidr: Optional[str] = Field(default=UNSET, alias="Cidr")
    """The CIDR block."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description."""


class PrefixListEntryDict(TypedDict):
    cidr: NotRequired[str]
    description: NotRequired[str]
