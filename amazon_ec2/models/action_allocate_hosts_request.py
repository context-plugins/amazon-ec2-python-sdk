from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.auto_placement import AutoPlacementOrStr
from .enums.host_maintenance import HostMaintenanceOrStr
from .enums.host_recovery import HostRecoveryOrStr
from .host_cpu_options_request import HostCpuOptionsRequest, HostCpuOptionsRequestDict
from .tag_specification import TagSpecification, TagSpecificationDict


class ActionAllocateHostsRequest(SdkBaseModel):
    action: Literal["AllocateHosts"] = Field(default="AllocateHosts", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    instance_family: Optional[str] = Field(default=UNSET, alias="InstanceFamily")
    """Specifies the instance family to be supported by the Dedicated Hosts. If you specify an instance family, the
    Dedicated Hosts support multiple instance types within that instance family. If you want the Dedicated Hosts to
    support a specific instance type only, omit this parameter and specify InstanceType instead. You cannot specify
    InstanceFamily and InstanceType in the same request."""

    tag_specifications: Optional[list[TagSpecification]] = Field(default=UNSET, alias="TagSpecifications")
    """The tags to apply to the Dedicated Host during creation."""

    host_recovery: Optional[HostRecoveryOrStr] = Field(default=UNSET, alias="HostRecovery")
    """Indicates whether to enable or disable host recovery for the Dedicated Host. Host recovery is disabled by
    default. For more information, see Host recovery in the Amazon EC2 User Guide. Default: off"""

    outpost_arn: Optional[str] = Field(default=UNSET, alias="OutpostArn")
    """The Amazon Resource Name (ARN) of the Amazon Web Services Outpost on which to allocate the Dedicated Host. If you
    specify OutpostArn, you can optionally specify AssetIds. If you are allocating the Dedicated Host in a Region, omit
    this parameter."""

    host_maintenance: Optional[HostMaintenanceOrStr] = Field(default=UNSET, alias="HostMaintenance")
    """Indicates whether to enable or disable host maintenance for the Dedicated Host. For more information, see Host
    maintenance in the Amazon EC2 User Guide."""

    asset_ids: Optional[list[str]] = Field(default=UNSET, alias="AssetIds")
    """The IDs of the Outpost hardware assets on which to allocate the Dedicated Hosts. Targeting specific hardware
    assets on an Outpost can help to minimize latency between your workloads. This parameter is supported only if you
    specify OutpostArn. If you are allocating the Dedicated Hosts in a Region, omit this parameter. If you specify this
    parameter, you can omit Quantity. In this case, Amazon EC2 allocates a Dedicated Host on each specified hardware
    asset. If you specify both AssetIds and Quantity, then the value for Quantity must be equal to the number of asset
    IDs specified."""

    availability_zone_id: Optional[str] = Field(default=UNSET, alias="AvailabilityZoneId")
    """The ID of the Availability Zone."""

    cpu_options: Optional[HostCpuOptionsRequest] = Field(default=UNSET, alias="CpuOptions")
    auto_placement: Optional[AutoPlacementOrStr] = Field(default=UNSET, alias="AutoPlacement")
    """Indicates whether the host accepts any untargeted instance launches that match its instance type configuration,
    or if it only accepts Host tenancy instance launches that specify its unique host ID. For more information, see
    Understanding auto-placement and affinity in the Amazon EC2 User Guide. Default: off"""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more
    information, see Ensuring Idempotency."""

    instance_type: Optional[str] = Field(default=UNSET, alias="InstanceType")
    """Specifies the instance type to be supported by the Dedicated Hosts. If you specify an instance type, the
    Dedicated Hosts support instances of the specified instance type only. If you want the Dedicated Hosts to support
    multiple instance types in a specific instance family, omit this parameter and specify InstanceFamily instead. You
    cannot specify InstanceType and InstanceFamily in the same request."""

    quantity: Optional[int] = Field(default=UNSET, alias="Quantity")
    """The number of Dedicated Hosts to allocate to your account with these parameters. If you are allocating the
    Dedicated Hosts on an Outpost, and you specify AssetIds, you can omit this parameter. In this case, Amazon EC2
    allocates a Dedicated Host on each specified hardware asset. If you specify both AssetIds and Quantity, then the
    value that you specify for Quantity must be equal to the number of asset IDs specified."""

    availability_zone: Optional[str] = Field(default=UNSET, alias="AvailabilityZone")
    """The Availability Zone in which to allocate the Dedicated Host."""


class ActionAllocateHostsRequestDict(TypedDict):
    action: Literal["AllocateHosts"]
    version: Literal["2016-11-15"]
    instance_family: NotRequired[str]
    tag_specifications: NotRequired[list[TagSpecificationDict]]
    host_recovery: NotRequired[HostRecoveryOrStr]
    outpost_arn: NotRequired[str]
    host_maintenance: NotRequired[HostMaintenanceOrStr]
    asset_ids: NotRequired[list[str]]
    availability_zone_id: NotRequired[str]
    cpu_options: NotRequired[HostCpuOptionsRequestDict]
    auto_placement: NotRequired[AutoPlacementOrStr]
    client_token: NotRequired[str]
    instance_type: NotRequired[str]
    quantity: NotRequired[int]
    availability_zone: NotRequired[str]
