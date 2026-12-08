from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RegisterImageResult(SdkBaseModel):
    image_id: Optional[str] = Field(default=UNSET, alias="ImageId")
    """The ID of the newly registered AMI."""


class RegisterImageResultDict(TypedDict):
    image_id: NotRequired[str]
