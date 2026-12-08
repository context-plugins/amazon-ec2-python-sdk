from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .initialization_status_details import InitializationStatusDetails, InitializationStatusDetailsDict
from .operator_response import OperatorResponse, OperatorResponseDict
from .volume_status_action import VolumeStatusAction, VolumeStatusActionDict
from .volume_status_attachment_status import VolumeStatusAttachmentStatus, VolumeStatusAttachmentStatusDict
from .volume_status_event import VolumeStatusEvent, VolumeStatusEventDict
from .volume_status_info import VolumeStatusInfo, VolumeStatusInfoDict


class VolumeStatusItem(SdkBaseModel):
    actions: Optional[list[VolumeStatusAction]] = Field(default=UNSET, alias="Actions")
    """The details of the operation."""

    availability_zone: Optional[str] = Field(default=UNSET, alias="AvailabilityZone")
    """The Availability Zone of the volume."""

    outpost_arn: Optional[str] = Field(default=UNSET, alias="OutpostArn")
    """The Amazon Resource Name (ARN) of the Outpost."""

    events: Optional[list[VolumeStatusEvent]] = Field(default=UNSET, alias="Events")
    """A list of events associated with the volume."""

    volume_id: Optional[str] = Field(default=UNSET, alias="VolumeId")
    """The volume ID."""

    volume_status: Optional[VolumeStatusInfo] = Field(default=UNSET, alias="VolumeStatus")
    attachment_statuses: Optional[list[VolumeStatusAttachmentStatus]] = Field(default=UNSET, alias="AttachmentStatuses")
    """Information about the instances to which the volume is attached."""

    initialization_status_details: Optional[InitializationStatusDetails] = Field(
        default=UNSET, alias="InitializationStatusDetails"
    )
    availability_zone_id: Optional[str] = Field(default=UNSET, alias="AvailabilityZoneId")
    """The ID of the Availability Zone."""

    operator: Optional[OperatorResponse] = Field(default=UNSET, alias="Operator")


class VolumeStatusItemDict(TypedDict):
    actions: NotRequired[list[VolumeStatusActionDict]]
    availability_zone: NotRequired[str]
    outpost_arn: NotRequired[str]
    events: NotRequired[list[VolumeStatusEventDict]]
    volume_id: NotRequired[str]
    volume_status: NotRequired[VolumeStatusInfoDict]
    attachment_statuses: NotRequired[list[VolumeStatusAttachmentStatusDict]]
    initialization_status_details: NotRequired[InitializationStatusDetailsDict]
    availability_zone_id: NotRequired[str]
    operator: NotRequired[OperatorResponseDict]
