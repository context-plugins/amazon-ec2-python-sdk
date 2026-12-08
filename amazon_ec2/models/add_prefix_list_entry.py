from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AddPrefixListEntry(SdkBaseModel):
    cidr: str = Field(alias="Cidr")
    """The CIDR block."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description for the entry. Constraints: Up to 255 characters in length."""


class AddPrefixListEntryDict(TypedDict):
    cidr: str
    description: NotRequired[str]
