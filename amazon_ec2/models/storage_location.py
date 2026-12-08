from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StorageLocation(SdkBaseModel):
    bucket: Optional[str] = Field(default=UNSET, alias="Bucket")
    """The name of the S3 bucket."""

    key: Optional[str] = Field(default=UNSET, alias="Key")
    """The key."""


class StorageLocationDict(TypedDict):
    bucket: NotRequired[str]
    key: NotRequired[str]
