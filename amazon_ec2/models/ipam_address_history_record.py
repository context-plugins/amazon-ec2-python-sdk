from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.resource_compliance_status import ResourceComplianceStatusOrStr
from .enums.resource_overlap_status import ResourceOverlapStatusOrStr
from .enums.resource_type_ipam_address_history_record import ResourceTypeIpamAddressHistoryRecordOrStr


class IpamAddressHistoryRecord(SdkBaseModel):
    resource_owner_id: Optional[str] = Field(default=UNSET, alias="ResourceOwnerId")
    """The ID of the resource owner."""

    resource_region: Optional[str] = Field(default=UNSET, alias="ResourceRegion")
    """The Amazon Web Services Region of the resource."""

    resource_type: Optional[ResourceTypeIpamAddressHistoryRecordOrStr] = Field(default=UNSET, alias="ResourceType")
    """The type of the resource."""

    resource_id: Optional[str] = Field(default=UNSET, alias="ResourceId")
    """The ID of the resource."""

    resource_cidr: Optional[str] = Field(default=UNSET, alias="ResourceCidr")
    """The CIDR of the resource."""

    resource_name: Optional[str] = Field(default=UNSET, alias="ResourceName")
    """The name of the resource."""

    resource_compliance_status: Optional[ResourceComplianceStatusOrStr] = Field(
        default=UNSET, alias="ResourceComplianceStatus"
    )
    """The compliance status of a resource. For more information on compliance statuses, see Monitor CIDR usage by
    resource in the Amazon VPC IPAM User Guide."""

    resource_overlap_status: Optional[ResourceOverlapStatusOrStr] = Field(default=UNSET, alias="ResourceOverlapStatus")
    """The overlap status of an IPAM resource. The overlap status tells you if the CIDR for a resource overlaps with
    another CIDR in the scope. For more information on overlap statuses, see Monitor CIDR usage by resource in the
    Amazon VPC IPAM User Guide."""

    vpc_id: Optional[str] = Field(default=UNSET, alias="VpcId")
    """The VPC ID of the resource."""

    sampled_start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="SampledStartTime")
    """Sampled start time of the resource-to-CIDR association within the IPAM scope. Changes are picked up in periodic
    snapshots, so the start time may have occurred before this specific time."""

    sampled_end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="SampledEndTime")
    """Sampled end time of the resource-to-CIDR association within the IPAM scope. Changes are picked up in periodic
    snapshots, so the end time may have occurred before this specific time."""


class IpamAddressHistoryRecordDict(TypedDict):
    resource_owner_id: NotRequired[str]
    resource_region: NotRequired[str]
    resource_type: NotRequired[ResourceTypeIpamAddressHistoryRecordOrStr]
    resource_id: NotRequired[str]
    resource_cidr: NotRequired[str]
    resource_name: NotRequired[str]
    resource_compliance_status: NotRequired[ResourceComplianceStatusOrStr]
    resource_overlap_status: NotRequired[ResourceOverlapStatusOrStr]
    vpc_id: NotRequired[str]
    sampled_start_time: NotRequired[RFC3339DateTime]
    sampled_end_time: NotRequired[RFC3339DateTime]
