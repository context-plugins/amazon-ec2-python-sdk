from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_attaching import StatusAttachingOrStr


class InstanceSecondaryInterfaceAttachment(SdkBaseModel):
    attach_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="AttachTime")
    """The timestamp when the attachment was created."""

    attachment_id: Optional[str] = Field(default=UNSET, alias="AttachmentId")
    """The ID of the attachment."""

    delete_on_termination: Optional[bool] = Field(default=UNSET, alias="DeleteOnTermination")
    """Indicates whether the secondary interface is deleted when the instance is terminated. The only supported value
    for this field is true."""

    device_index: Optional[int] = Field(default=UNSET, alias="DeviceIndex")
    """The device index of the secondary interface."""

    status: Optional[StatusAttachingOrStr] = Field(default=UNSET, alias="Status")
    """The attachment state."""

    network_card_index: Optional[int] = Field(default=UNSET, alias="NetworkCardIndex")
    """The index of the network card."""


class InstanceSecondaryInterfaceAttachmentDict(TypedDict):
    attach_time: NotRequired[RFC3339DateTime]
    attachment_id: NotRequired[str]
    delete_on_termination: NotRequired[bool]
    device_index: NotRequired[int]
    status: NotRequired[StatusAttachingOrStr]
    network_card_index: NotRequired[int]
