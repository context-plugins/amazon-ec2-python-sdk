from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .attachment_ena_srd_specification import AttachmentEnaSrdSpecification, AttachmentEnaSrdSpecificationDict
from .enums.status_amazon_elastic_compute_cloud_instance_attribute_api import (
    StatusAmazonElasticComputeCloudInstanceAttributeApiOrStr,
)


class NetworkInterfaceAttachment(SdkBaseModel):
    attach_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="AttachTime")
    """The timestamp indicating when the attachment initiated."""

    attachment_id: Optional[str] = Field(default=UNSET, alias="AttachmentId")
    """The ID of the network interface attachment."""

    delete_on_termination: Optional[bool] = Field(default=UNSET, alias="DeleteOnTermination")
    """Indicates whether the network interface is deleted when the instance is terminated."""

    device_index: Optional[int] = Field(default=UNSET, alias="DeviceIndex")
    """The device index of the network interface attachment on the instance."""

    network_card_index: Optional[int] = Field(default=UNSET, alias="NetworkCardIndex")
    """The index of the network card."""

    instance_id: Optional[str] = Field(default=UNSET, alias="InstanceId")
    """The ID of the instance."""

    instance_owner_id: Optional[str] = Field(default=UNSET, alias="InstanceOwnerId")
    """The Amazon Web Services account ID of the owner of the instance."""

    status: Optional[StatusAmazonElasticComputeCloudInstanceAttributeApiOrStr] = Field(default=UNSET, alias="Status")
    """The attachment state."""

    ena_srd_specification: Optional[AttachmentEnaSrdSpecification] = Field(default=UNSET, alias="EnaSrdSpecification")
    ena_queue_count: Optional[int] = Field(default=UNSET, alias="EnaQueueCount")
    """The number of ENA queues created with the instance."""


class NetworkInterfaceAttachmentDict(TypedDict):
    attach_time: NotRequired[RFC3339DateTime]
    attachment_id: NotRequired[str]
    delete_on_termination: NotRequired[bool]
    device_index: NotRequired[int]
    network_card_index: NotRequired[int]
    instance_id: NotRequired[str]
    instance_owner_id: NotRequired[str]
    status: NotRequired[StatusAmazonElasticComputeCloudInstanceAttributeApiOrStr]
    ena_srd_specification: NotRequired[AttachmentEnaSrdSpecificationDict]
    ena_queue_count: NotRequired[int]
