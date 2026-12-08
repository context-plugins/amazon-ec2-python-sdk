from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateRestoreImageTaskResult(SdkBaseModel):
    image_id: Optional[str] = Field(default=UNSET, alias="ImageId")
    """The AMI ID."""


class CreateRestoreImageTaskResultDict(TypedDict):
    image_id: NotRequired[str]
