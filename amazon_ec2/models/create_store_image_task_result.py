from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateStoreImageTaskResult(SdkBaseModel):
    object_key: Optional[str] = Field(default=UNSET, alias="ObjectKey")
    """The name of the stored AMI object in the S3 bucket."""


class CreateStoreImageTaskResultDict(TypedDict):
    object_key: NotRequired[str]
