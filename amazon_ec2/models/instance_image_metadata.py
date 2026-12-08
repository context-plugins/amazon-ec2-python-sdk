from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.instance_type_variant_zyktke import InstanceTypeVariantZyktkeOrStr
from .image_metadata import ImageMetadata, ImageMetadataDict
from .instance_state import InstanceState, InstanceStateDict
from .operator_response import OperatorResponse, OperatorResponseDict
from .tag_model import TagModel, TagModelDict


class InstanceImageMetadata(SdkBaseModel):
    instance_id: Optional[str] = Field(default=UNSET, alias="InstanceId")
    """The ID of the instance."""

    instance_type: Optional[InstanceTypeVariantZyktkeOrStr] = Field(default=UNSET, alias="InstanceType")
    """The instance type."""

    launch_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LaunchTime")
    """The time the instance was launched."""

    availability_zone: Optional[str] = Field(default=UNSET, alias="AvailabilityZone")
    """The Availability Zone or Local Zone of the instance."""

    zone_id: Optional[str] = Field(default=UNSET, alias="ZoneId")
    """The ID of the Availability Zone or Local Zone of the instance."""

    state: Optional[InstanceState] = Field(default=UNSET, alias="State")
    owner_id: Optional[str] = Field(default=UNSET, alias="OwnerId")
    """The ID of the Amazon Web Services account that owns the instance."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """Any tags assigned to the instance."""

    image_metadata: Optional[ImageMetadata] = Field(default=UNSET, alias="ImageMetadata")
    operator: Optional[OperatorResponse] = Field(default=UNSET, alias="Operator")


class InstanceImageMetadataDict(TypedDict):
    instance_id: NotRequired[str]
    instance_type: NotRequired[InstanceTypeVariantZyktkeOrStr]
    launch_time: NotRequired[RFC3339DateTime]
    availability_zone: NotRequired[str]
    zone_id: NotRequired[str]
    state: NotRequired[InstanceStateDict]
    owner_id: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
    image_metadata: NotRequired[ImageMetadataDict]
    operator: NotRequired[OperatorResponseDict]
