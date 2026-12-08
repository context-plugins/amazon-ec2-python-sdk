from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.architecture_import_instance_launch_specification import ArchitectureImportInstanceLaunchSpecificationOrStr
from .enums.instance_initiated_shutdown_behavior import InstanceInitiatedShutdownBehaviorOrStr
from .enums.instance_type_import_instance_launch_specification import InstanceTypeImportInstanceLaunchSpecificationOrStr
from .placement import Placement, PlacementDict
from .user_data import UserData, UserDataDict


class ImportInstanceLaunchSpecification(SdkBaseModel):
    architecture: Optional[ArchitectureImportInstanceLaunchSpecificationOrStr] = Field(
        default=UNSET, alias="Architecture"
    )
    """The architecture of the instance."""

    group_names: Optional[list[str]] = Field(default=UNSET, alias="GroupNames")
    """The security group names."""

    group_ids: Optional[list[str]] = Field(default=UNSET, alias="GroupIds")
    """The security group IDs."""

    additional_info: Optional[str] = Field(default=UNSET, alias="AdditionalInfo")
    """Reserved."""

    user_data: Optional[UserData] = Field(default=UNSET, alias="UserData")
    instance_type: Optional[InstanceTypeImportInstanceLaunchSpecificationOrStr] = Field(
        default=UNSET, alias="InstanceType"
    )
    """The instance type. For more information about the instance types that you can import, see Instance Types in the
    VM Import/Export User Guide."""

    placement: Optional[Placement] = Field(default=UNSET, alias="Placement")
    monitoring: Optional[bool] = Field(default=UNSET, alias="Monitoring")
    """Indicates whether monitoring is enabled."""

    subnet_id: Optional[str] = Field(default=UNSET, alias="SubnetId")
    """[EC2-VPC] The ID of the subnet in which to launch the instance."""

    instance_initiated_shutdown_behavior: Optional[InstanceInitiatedShutdownBehaviorOrStr] = Field(
        default=UNSET, alias="InstanceInitiatedShutdownBehavior"
    )
    """Indicates whether an instance stops or terminates when you initiate shutdown from the instance (using the
    operating system command for system shutdown)."""

    private_ip_address: Optional[str] = Field(default=UNSET, alias="PrivateIpAddress")
    """[EC2-VPC] An available IP address from the IP address range of the subnet."""


class ImportInstanceLaunchSpecificationDict(TypedDict):
    architecture: NotRequired[ArchitectureImportInstanceLaunchSpecificationOrStr]
    group_names: NotRequired[list[str]]
    group_ids: NotRequired[list[str]]
    additional_info: NotRequired[str]
    user_data: NotRequired[UserDataDict]
    instance_type: NotRequired[InstanceTypeImportInstanceLaunchSpecificationOrStr]
    placement: NotRequired[PlacementDict]
    monitoring: NotRequired[bool]
    subnet_id: NotRequired[str]
    instance_initiated_shutdown_behavior: NotRequired[InstanceInitiatedShutdownBehaviorOrStr]
    private_ip_address: NotRequired[str]
