from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CopyImageResult(SdkBaseModel):
    image_id: Optional[str] = Field(default=UNSET, alias="ImageId")
    """The ID of the new AMI."""


class CopyImageResultDict(TypedDict):
    image_id: NotRequired[str]
