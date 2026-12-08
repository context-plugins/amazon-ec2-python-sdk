from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TagModel(SdkBaseModel):
    key: Optional[str] = Field(default=UNSET, alias="Key")
    """The key of the tag. Constraints: Tag keys are case-sensitive and accept a maximum of 127 Unicode characters. May
    not begin with aws:."""

    value: Optional[str] = Field(default=UNSET, alias="Value")
    """The value of the tag. Constraints: Tag values are case-sensitive and accept a maximum of 256 Unicode
    characters."""


class TagModelDict(TypedDict):
    key: NotRequired[str]
    value: NotRequired[str]
