from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateImageResult(SdkBaseModel):
    image_id: Optional[str] = Field(default=UNSET, alias="ImageId")
    """The ID of the new AMI."""


class CreateImageResultDict(TypedDict):
    image_id: NotRequired[str]
