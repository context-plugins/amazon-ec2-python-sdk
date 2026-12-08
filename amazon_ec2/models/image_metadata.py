from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state_image_metadata import StateImageMetadataOrStr
from .image_watermark import ImageWatermark, ImageWatermarkDict


class ImageMetadata(SdkBaseModel):
    image_id: Optional[str] = Field(default=UNSET, alias="ImageId")
    """The ID of the AMI."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the AMI."""

    owner_id: Optional[str] = Field(default=UNSET, alias="OwnerId")
    """The ID of the Amazon Web Services account that owns the AMI."""

    state: Optional[StateImageMetadataOrStr] = Field(default=UNSET, alias="State")
    """The current state of the AMI. If the state is available, the AMI is successfully registered and can be used to
    launch an instance."""

    image_owner_alias: Optional[str] = Field(default=UNSET, alias="ImageOwnerAlias")
    """The alias of the AMI owner. Valid values: amazon | aws-backup-vault | aws-marketplace"""

    creation_date: Optional[str] = Field(default=UNSET, alias="CreationDate")
    """The date and time the AMI was created."""

    deprecation_time: Optional[str] = Field(default=UNSET, alias="DeprecationTime")
    """The deprecation date and time of the AMI, in UTC, in the following format: YYYY-MM-DDTHH:MM:SSZ."""

    image_allowed: Optional[bool] = Field(default=UNSET, alias="ImageAllowed")
    """If true, the AMI satisfies the criteria for Allowed AMIs and can be discovered and used in the account. If false,
    the AMI can't be discovered or used in the account. For more information, see Control the discovery and use of AMIs
    in Amazon EC2 with Allowed AMIs in Amazon EC2 User Guide."""

    is_public: Optional[bool] = Field(default=UNSET, alias="IsPublic")
    """Indicates whether the AMI has public launch permissions. A value of true means this AMI has public launch
    permissions, while false means it has only implicit (AMI owner) or explicit (shared with your account) launch
    permissions."""

    image_watermarks: Optional[list[ImageWatermark]] = Field(default=UNSET, alias="ImageWatermarks")
    """The watermarks attached to the AMI."""


class ImageMetadataDict(TypedDict):
    image_id: NotRequired[str]
    name: NotRequired[str]
    owner_id: NotRequired[str]
    state: NotRequired[StateImageMetadataOrStr]
    image_owner_alias: NotRequired[str]
    creation_date: NotRequired[str]
    deprecation_time: NotRequired[str]
    image_allowed: NotRequired[bool]
    is_public: NotRequired[bool]
    image_watermarks: NotRequired[list[ImageWatermarkDict]]
