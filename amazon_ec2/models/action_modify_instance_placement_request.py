from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.affinity import AffinityOrStr
from .enums.tenancy_host import TenancyHostOrStr


class ActionModifyInstancePlacementRequest(SdkBaseModel):
    action: Literal["ModifyInstancePlacement"] = Field(default="ModifyInstancePlacement", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    group_name: Optional[str] = Field(default=UNSET, alias="GroupName")
    """The name of the placement group in which to place the instance. For spread placement groups, the instance must
    have a tenancy of default. For cluster and partition placement groups, the instance must have a tenancy of default
    or dedicated. To remove an instance from a placement group, specify an empty string ("")."""

    partition_number: Optional[int] = Field(default=UNSET, alias="PartitionNumber")
    """The number of the partition in which to place the instance. Valid only if the placement group strategy is set to
    partition."""

    host_resource_group_arn: Optional[str] = Field(default=UNSET, alias="HostResourceGroupArn")
    """The ARN of the host resource group in which to place the instance. The instance must have a tenancy of host to
    specify this parameter."""

    group_id: Optional[str] = Field(default=UNSET, alias="GroupId")
    """The Group Id of a placement group. You must specify the Placement Group Group Id to launch an instance in a
    shared placement group."""

    instance_id: str = Field(alias="InstanceId")
    """The ID of the instance that you are modifying."""

    tenancy: Optional[TenancyHostOrStr] = Field(default=UNSET, alias="Tenancy")
    """The tenancy for the instance. For T3 instances, you must launch the instance on a Dedicated Host to use a tenancy
    of host. You can't change the tenancy from host to dedicated or default. Attempting to make one of these unsupported
    tenancy changes results in an InvalidRequest error code."""

    affinity: Optional[AffinityOrStr] = Field(default=UNSET, alias="Affinity")
    """The affinity setting for the instance. For more information, see Host affinity in the Amazon EC2 User Guide."""

    host_id: Optional[str] = Field(default=UNSET, alias="HostId")
    """The ID of the Dedicated Host with which to associate the instance."""


class ActionModifyInstancePlacementRequestDict(TypedDict):
    action: Literal["ModifyInstancePlacement"]
    version: Literal["2016-11-15"]
    group_name: NotRequired[str]
    partition_number: NotRequired[int]
    host_resource_group_arn: NotRequired[str]
    group_id: NotRequired[str]
    instance_id: str
    tenancy: NotRequired[TenancyHostOrStr]
    affinity: NotRequired[AffinityOrStr]
    host_id: NotRequired[str]
