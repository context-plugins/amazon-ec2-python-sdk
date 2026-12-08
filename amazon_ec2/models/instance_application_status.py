from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .application_status import ApplicationStatus, ApplicationStatusDict
from .tag_model import TagModel, TagModelDict


class InstanceApplicationStatus(SdkBaseModel):
    instance_id: Optional[str] = Field(default=UNSET, alias="InstanceId")
    """The ID of the instance."""

    availability_zone: Optional[str] = Field(default=UNSET, alias="AvailabilityZone")
    """The Availability Zone of the instance."""

    availability_zone_id: Optional[str] = Field(default=UNSET, alias="AvailabilityZoneId")
    """The ID of the Availability Zone of the instance."""

    application_status: Optional[ApplicationStatus] = Field(default=UNSET, alias="ApplicationStatus")
    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags assigned to the instance."""


class InstanceApplicationStatusDict(TypedDict):
    instance_id: NotRequired[str]
    availability_zone: NotRequired[str]
    availability_zone_id: NotRequired[str]
    application_status: NotRequired[ApplicationStatusDict]
    tags: NotRequired[list[TagModelDict]]
