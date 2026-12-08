from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .available_capacity import AvailableCapacity, AvailableCapacityDict
from .enums.allows_multiple_instance_types import AllowsMultipleInstanceTypesOrStr
from .enums.auto_placement_host import AutoPlacementHostOrStr
from .enums.host_maintenance_host import HostMaintenanceHostOrStr
from .enums.host_recovery_host import HostRecoveryHostOrStr
from .enums.state_host import StateHostOrStr
from .host_cpu_options import HostCpuOptions, HostCpuOptionsDict
from .host_instance import HostInstance, HostInstanceDict
from .host_properties import HostProperties, HostPropertiesDict
from .tag_model import TagModel, TagModelDict


class Host(SdkBaseModel):
    auto_placement: Optional[AutoPlacementHostOrStr] = Field(default=UNSET, alias="AutoPlacement")
    """Whether auto-placement is on or off."""

    availability_zone: Optional[str] = Field(default=UNSET, alias="AvailabilityZone")
    """The Availability Zone of the Dedicated Host."""

    available_capacity: Optional[AvailableCapacity] = Field(default=UNSET, alias="AvailableCapacity")
    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more
    information, see Ensuring Idempotency."""

    host_id: Optional[str] = Field(default=UNSET, alias="HostId")
    """The ID of the Dedicated Host."""

    host_properties: Optional[HostProperties] = Field(default=UNSET, alias="HostProperties")
    host_reservation_id: Optional[str] = Field(default=UNSET, alias="HostReservationId")
    """The reservation ID of the Dedicated Host. This returns a null response if the Dedicated Host doesn't have an
    associated reservation."""

    instances: Optional[list[HostInstance]] = Field(default=UNSET, alias="Instances")
    """The IDs and instance type that are currently running on the Dedicated Host."""

    state: Optional[StateHostOrStr] = Field(default=UNSET, alias="State")
    """The Dedicated Host's state."""

    allocation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="AllocationTime")
    """The time that the Dedicated Host was allocated."""

    release_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ReleaseTime")
    """The time that the Dedicated Host was released."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """Any tags assigned to the Dedicated Host."""

    host_recovery: Optional[HostRecoveryHostOrStr] = Field(default=UNSET, alias="HostRecovery")
    """Indicates whether host recovery is enabled or disabled for the Dedicated Host."""

    allows_multiple_instance_types: Optional[AllowsMultipleInstanceTypesOrStr] = Field(
        default=UNSET, alias="AllowsMultipleInstanceTypes"
    )
    """Indicates whether the Dedicated Host supports multiple instance types of the same instance family. If the value
    is on, the Dedicated Host supports multiple instance types in the instance family. If the value is off, the
    Dedicated Host supports a single instance type only."""

    owner_id: Optional[str] = Field(default=UNSET, alias="OwnerId")
    """The ID of the Amazon Web Services account that owns the Dedicated Host."""

    availability_zone_id: Optional[str] = Field(default=UNSET, alias="AvailabilityZoneId")
    """The ID of the Availability Zone in which the Dedicated Host is allocated."""

    member_of_service_linked_resource_group: Optional[bool] = Field(
        default=UNSET, alias="MemberOfServiceLinkedResourceGroup"
    )
    """Indicates whether the Dedicated Host is in a host resource group. If memberOfServiceLinkedResourceGroup is true,
    the host is in a host resource group; otherwise, it is not."""

    outpost_arn: Optional[str] = Field(default=UNSET, alias="OutpostArn")
    """The Amazon Resource Name (ARN) of the Amazon Web Services Outpost on which the Dedicated Host is allocated."""

    host_maintenance: Optional[HostMaintenanceHostOrStr] = Field(default=UNSET, alias="HostMaintenance")
    """Indicates whether host maintenance is enabled or disabled for the Dedicated Host."""

    asset_id: Optional[str] = Field(default=UNSET, alias="AssetId")
    """The ID of the Outpost hardware asset on which the Dedicated Host is allocated."""

    cpu_options: Optional[HostCpuOptions] = Field(default=UNSET, alias="CpuOptions")


class HostDict(TypedDict):
    auto_placement: NotRequired[AutoPlacementHostOrStr]
    availability_zone: NotRequired[str]
    available_capacity: NotRequired[AvailableCapacityDict]
    client_token: NotRequired[str]
    host_id: NotRequired[str]
    host_properties: NotRequired[HostPropertiesDict]
    host_reservation_id: NotRequired[str]
    instances: NotRequired[list[HostInstanceDict]]
    state: NotRequired[StateHostOrStr]
    allocation_time: NotRequired[RFC3339DateTime]
    release_time: NotRequired[RFC3339DateTime]
    tags: NotRequired[list[TagModelDict]]
    host_recovery: NotRequired[HostRecoveryHostOrStr]
    allows_multiple_instance_types: NotRequired[AllowsMultipleInstanceTypesOrStr]
    owner_id: NotRequired[str]
    availability_zone_id: NotRequired[str]
    member_of_service_linked_resource_group: NotRequired[bool]
    outpost_arn: NotRequired[str]
    host_maintenance: NotRequired[HostMaintenanceHostOrStr]
    asset_id: NotRequired[str]
    cpu_options: NotRequired[HostCpuOptionsDict]
