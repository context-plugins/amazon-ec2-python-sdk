from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .s3_storage import S3Storage, S3StorageDict


class Storage(SdkBaseModel):
    s3: Optional[S3Storage] = Field(default=UNSET, alias="S3")


class StorageDict(TypedDict):
    s3: NotRequired[S3StorageDict]
