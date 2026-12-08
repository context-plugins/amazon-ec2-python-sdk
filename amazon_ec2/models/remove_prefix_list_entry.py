from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RemovePrefixListEntry(SdkBaseModel):
    cidr: str = Field(alias="Cidr")
    """The CIDR block."""


class RemovePrefixListEntryDict(TypedDict):
    cidr: str
