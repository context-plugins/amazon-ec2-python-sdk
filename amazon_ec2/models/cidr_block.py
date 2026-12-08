from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CidrBlock(SdkBaseModel):
    cidr_block: Optional[str] = Field(default=UNSET, alias="CidrBlock")
    """The IPv4 CIDR block."""


class CidrBlockDict(TypedDict):
    cidr_block: NotRequired[str]
