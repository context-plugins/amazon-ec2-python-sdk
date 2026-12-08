from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_amazon_elastic_compute_cloud_instance_attribute_api import (
    StatusAmazonElasticComputeCloudInstanceAttributeApiOrStr,
)
from .operator_response import OperatorResponse, OperatorResponseDict


class EbsInstanceBlockDevice(SdkBaseModel):
    attach_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="AttachTime")
    """The time stamp when the attachment initiated."""

    delete_on_termination: Optional[bool] = Field(default=UNSET, alias="DeleteOnTermination")
    """Indicates whether the volume is deleted on instance termination."""

    status: Optional[StatusAmazonElasticComputeCloudInstanceAttributeApiOrStr] = Field(default=UNSET, alias="Status")
    """The attachment state."""

    volume_id: Optional[str] = Field(default=UNSET, alias="VolumeId")
    """The ID of the EBS volume."""

    associated_resource: Optional[str] = Field(default=UNSET, alias="AssociatedResource")
    """The ARN of the Amazon Web Services-managed resource to which the volume is attached."""

    volume_owner_id: Optional[str] = Field(default=UNSET, alias="VolumeOwnerId")
    """The ID of the Amazon Web Services account that owns the volume. This parameter is returned only for volumes that
    are attached to Amazon Web Services-managed resources."""

    operator: Optional[OperatorResponse] = Field(default=UNSET, alias="Operator")
    ebs_card_index: Optional[int] = Field(default=UNSET, alias="EbsCardIndex")
    """The index of the EBS card. Some instance types support multiple EBS cards. The default EBS card index is 0."""


class EbsInstanceBlockDeviceDict(TypedDict):
    attach_time: NotRequired[RFC3339DateTime]
    delete_on_termination: NotRequired[bool]
    status: NotRequired[StatusAmazonElasticComputeCloudInstanceAttributeApiOrStr]
    volume_id: NotRequired[str]
    associated_resource: NotRequired[str]
    volume_owner_id: NotRequired[str]
    operator: NotRequired[OperatorResponseDict]
    ebs_card_index: NotRequired[int]
