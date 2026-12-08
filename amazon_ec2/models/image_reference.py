from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.resource_type_image_reference import ResourceTypeImageReferenceOrStr


class ImageReference(SdkBaseModel):
    image_id: Optional[str] = Field(default=UNSET, alias="ImageId")
    """The ID of the referenced image."""

    resource_type: Optional[ResourceTypeImageReferenceOrStr] = Field(default=UNSET, alias="ResourceType")
    """The type of resource referencing the image."""

    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name (ARN) of the resource referencing the image."""


class ImageReferenceDict(TypedDict):
    image_id: NotRequired[str]
    resource_type: NotRequired[ResourceTypeImageReferenceOrStr]
    arn: NotRequired[str]
