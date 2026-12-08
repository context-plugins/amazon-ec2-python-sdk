from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.auto_placement_variant_qpcett import AutoPlacementVariantQpcettOrStr
from .enums.host_maintenance import HostMaintenanceOrStr
from .enums.host_recovery_variant_qeumly import HostRecoveryVariantQeumlyOrStr


class ActionModifyHostsRequest(SdkBaseModel):
    action: Literal["ModifyHosts"] = Field(default="ModifyHosts", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    host_recovery: Optional[HostRecoveryVariantQeumlyOrStr] = Field(default=UNSET, alias="HostRecovery")
    """Indicates whether to enable or disable host recovery for the Dedicated Host. For more information, see Host
    recovery in the Amazon EC2 User Guide."""

    instance_type: Optional[str] = Field(default=UNSET, alias="InstanceType")
    """Specifies the instance type to be supported by the Dedicated Host. Specify this parameter to modify a Dedicated
    Host to support only a specific instance type. If you want to modify a Dedicated Host to support multiple instance
    types in its current instance family, omit this parameter and specify InstanceFamily instead. You cannot specify
    InstanceType and InstanceFamily in the same request."""

    instance_family: Optional[str] = Field(default=UNSET, alias="InstanceFamily")
    """Specifies the instance family to be supported by the Dedicated Host. Specify this parameter to modify a Dedicated
    Host to support multiple instance types within its current instance family. If you want to modify a Dedicated Host
    to support a specific instance type only, omit this parameter and specify InstanceType instead. You cannot specify
    InstanceFamily and InstanceType in the same request."""

    host_maintenance: Optional[HostMaintenanceOrStr] = Field(default=UNSET, alias="HostMaintenance")
    """Indicates whether to enable or disable host maintenance for the Dedicated Host. For more information, see Host
    maintenance in the Amazon EC2 User Guide."""

    host_ids: list[str] = Field(alias="HostIds")
    """The IDs of the Dedicated Hosts to modify."""

    auto_placement: Optional[AutoPlacementVariantQpcettOrStr] = Field(default=UNSET, alias="AutoPlacement")
    """Specify whether to enable or disable auto-placement."""


class ActionModifyHostsRequestDict(TypedDict):
    action: Literal["ModifyHosts"]
    version: Literal["2016-11-15"]
    host_recovery: NotRequired[HostRecoveryVariantQeumlyOrStr]
    instance_type: NotRequired[str]
    instance_family: NotRequired[str]
    host_maintenance: NotRequired[HostMaintenanceOrStr]
    host_ids: list[str]
    auto_placement: NotRequired[AutoPlacementVariantQpcettOrStr]
