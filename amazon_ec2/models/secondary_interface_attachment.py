from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_secondary_interface_attachment import StatusSecondaryInterfaceAttachmentOrStr


class SecondaryInterfaceAttachment(SdkBaseModel):
    attachment_id: Optional[str] = Field(default=UNSET, alias="AttachmentId")
    """The ID of the attachment."""

    attach_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="AttachTime")
    """The timestamp when the attachment was created."""

    delete_on_termination: Optional[bool] = Field(default=UNSET, alias="DeleteOnTermination")
    """Indicates whether the secondary interface is deleted when the instance is terminated. The only supported value
    for this field is true."""

    device_index: Optional[int] = Field(default=UNSET, alias="DeviceIndex")
    """The device index of the secondary interface."""

    instance_id: Optional[str] = Field(default=UNSET, alias="InstanceId")
    """The ID of the instance to which the secondary interface is attached."""

    instance_owner_id: Optional[str] = Field(default=UNSET, alias="InstanceOwnerId")
    """The Amazon Web Services account ID of the owner of the instance."""

    network_card_index: Optional[int] = Field(default=UNSET, alias="NetworkCardIndex")
    """The index of the network card."""

    status: Optional[StatusSecondaryInterfaceAttachmentOrStr] = Field(default=UNSET, alias="Status")
    """The attachment state."""


class SecondaryInterfaceAttachmentDict(TypedDict):
    attachment_id: NotRequired[str]
    attach_time: NotRequired[RFC3339DateTime]
    delete_on_termination: NotRequired[bool]
    device_index: NotRequired[int]
    instance_id: NotRequired[str]
    instance_owner_id: NotRequired[str]
    network_card_index: NotRequired[int]
    status: NotRequired[StatusSecondaryInterfaceAttachmentOrStr]
