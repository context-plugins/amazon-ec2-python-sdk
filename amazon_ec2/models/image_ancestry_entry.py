from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ImageAncestryEntry(SdkBaseModel):
    creation_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationDate")
    """The date and time when this AMI was created."""

    image_id: Optional[str] = Field(default=UNSET, alias="ImageId")
    """The ID of this AMI."""

    image_owner_alias: Optional[str] = Field(default=UNSET, alias="ImageOwnerAlias")
    """The owner alias (amazon | aws-backup-vault | aws-marketplace ) of this AMI, if one is assigned. Otherwise, the
    value is null."""

    source_image_id: Optional[str] = Field(default=UNSET, alias="SourceImageId")
    """The ID of the parent AMI."""

    source_image_region: Optional[str] = Field(default=UNSET, alias="SourceImageRegion")
    """The Amazon Web Services Region of the parent AMI."""


class ImageAncestryEntryDict(TypedDict):
    creation_date: NotRequired[RFC3339DateTime]
    image_id: NotRequired[str]
    image_owner_alias: NotRequired[str]
    source_image_id: NotRequired[str]
    source_image_region: NotRequired[str]
