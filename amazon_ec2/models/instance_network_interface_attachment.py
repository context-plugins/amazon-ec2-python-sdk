from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_attaching import StatusAttachingOrStr
from .instance_attachment_ena_srd_specification import (
    InstanceAttachmentEnaSrdSpecification,
    InstanceAttachmentEnaSrdSpecificationDict,
)


class InstanceNetworkInterfaceAttachment(SdkBaseModel):
    attach_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="AttachTime")
    """The time stamp when the attachment initiated."""

    attachment_id: Optional[str] = Field(default=UNSET, alias="AttachmentId")
    """The ID of the network interface attachment."""

    delete_on_termination: Optional[bool] = Field(default=UNSET, alias="DeleteOnTermination")
    """Indicates whether the network interface is deleted when the instance is terminated."""

    device_index: Optional[int] = Field(default=UNSET, alias="DeviceIndex")
    """The index of the device on the instance for the network interface attachment."""

    status: Optional[StatusAttachingOrStr] = Field(default=UNSET, alias="Status")
    """The attachment state."""

    network_card_index: Optional[int] = Field(default=UNSET, alias="NetworkCardIndex")
    """The index of the network card."""

    ena_srd_specification: Optional[InstanceAttachmentEnaSrdSpecification] = Field(
        default=UNSET, alias="EnaSrdSpecification"
    )
    ena_queue_count: Optional[int] = Field(default=UNSET, alias="EnaQueueCount")
    """The number of ENA queues created with the instance."""


class InstanceNetworkInterfaceAttachmentDict(TypedDict):
    attach_time: NotRequired[RFC3339DateTime]
    attachment_id: NotRequired[str]
    delete_on_termination: NotRequired[bool]
    device_index: NotRequired[int]
    status: NotRequired[StatusAttachingOrStr]
    network_card_index: NotRequired[int]
    ena_srd_specification: NotRequired[InstanceAttachmentEnaSrdSpecificationDict]
    ena_queue_count: NotRequired[int]
