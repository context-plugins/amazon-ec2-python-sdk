from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class S3ObjectTag(SdkBaseModel):
    key: Optional[str] = Field(default=UNSET, alias="Key")
    """The key of the tag. Constraints: Tag keys are case-sensitive and can be up to 128 Unicode characters in length.
    May not begin with aws:."""

    value: Optional[str] = Field(default=UNSET, alias="Value")
    """The value of the tag. Constraints: Tag values are case-sensitive and can be up to 256 Unicode characters in
    length."""


class S3ObjectTagDict(TypedDict):
    key: NotRequired[str]
    value: NotRequired[str]
