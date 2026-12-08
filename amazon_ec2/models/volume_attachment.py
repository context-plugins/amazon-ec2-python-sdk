from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.state_volume_attachment import StateVolumeAttachmentOrStr


class VolumeAttachment(SdkBaseModel):
    delete_on_termination: Optional[bool] = Field(default=UNSET, alias="DeleteOnTermination")
    """Indicates whether the EBS volume is deleted on instance termination."""

    associated_resource: Optional[str] = Field(default=UNSET, alias="AssociatedResource")
    """The ARN of the Amazon Web Services-managed resource to which the volume is attached."""

    instance_owning_service: Optional[str] = Field(default=UNSET, alias="InstanceOwningService")
    """The service principal of the Amazon Web Services service that owns the underlying resource to which the volume is
    attached. This parameter is returned only for volumes that are attached to Amazon Web Services-managed resources."""

    ebs_card_index: Optional[int] = Field(default=UNSET, alias="EbsCardIndex")
    """The index of the EBS card. Some instance types support multiple EBS cards. The default EBS card index is 0."""

    volume_id: Optional[str] = Field(default=UNSET, alias="VolumeId")
    """The ID of the volume."""

    instance_id: Optional[str] = Field(default=UNSET, alias="InstanceId")
    """The ID of the instance. If the volume is attached to an Amazon Web Services-managed resource, this parameter
    returns null."""

    device: Optional[str] = Field(default=UNSET, alias="Device")
    """The device name. If the volume is attached to an Amazon Web Services-managed resource, this parameter returns
    null."""

    state: Optional[StateVolumeAttachmentOrStr] = Field(default=UNSET, alias="State")
    """The attachment state of the volume."""

    attach_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="AttachTime")
    """The time stamp when the attachment initiated."""


class VolumeAttachmentDict(TypedDict):
    delete_on_termination: NotRequired[bool]
    associated_resource: NotRequired[str]
    instance_owning_service: NotRequired[str]
    ebs_card_index: NotRequired[int]
    volume_id: NotRequired[str]
    instance_id: NotRequired[str]
    device: NotRequired[str]
    state: NotRequired[StateVolumeAttachmentOrStr]
    attach_time: NotRequired[RFC3339DateTime]
