from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.instance_type_reserved_instances_configuration import InstanceTypeReservedInstancesConfigurationOrStr
from .enums.scope import ScopeOrStr


class ReservedInstancesConfiguration(SdkBaseModel):
    availability_zone: Optional[str] = Field(default=UNSET, alias="AvailabilityZone")
    """The Availability Zone for the modified Reserved Instances."""

    instance_count: Optional[int] = Field(default=UNSET, alias="InstanceCount")
    """The number of modified Reserved Instances. This is a required field for a request."""

    instance_type: Optional[InstanceTypeReservedInstancesConfigurationOrStr] = Field(
        default=UNSET, alias="InstanceType"
    )
    """The instance type for the modified Reserved Instances."""

    platform: Optional[str] = Field(default=UNSET, alias="Platform")
    """The network platform of the modified Reserved Instances."""

    scope: Optional[ScopeOrStr] = Field(default=UNSET, alias="Scope")
    """Whether the Reserved Instance is applied to instances in a Region or instances in a specific Availability
    Zone."""

    availability_zone_id: Optional[str] = Field(default=UNSET, alias="AvailabilityZoneId")
    """The ID of the Availability Zone."""


class ReservedInstancesConfigurationDict(TypedDict):
    availability_zone: NotRequired[str]
    instance_count: NotRequired[int]
    instance_type: NotRequired[InstanceTypeReservedInstancesConfigurationOrStr]
    platform: NotRequired[str]
    scope: NotRequired[ScopeOrStr]
    availability_zone_id: NotRequired[str]
