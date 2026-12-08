from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.target_capacity_unit_type_target_capacity_specification import (
    TargetCapacityUnitTypeTargetCapacitySpecificationOrStr,
)
from .instance_requirements_with_metadata_request import (
    InstanceRequirementsWithMetadataRequest,
    InstanceRequirementsWithMetadataRequestDict,
)


class ActionGetSpotPlacementScoresRequest(SdkBaseModel):
    action: Literal["GetSpotPlacementScores"] = Field(default="GetSpotPlacementScores", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    instance_types: Optional[list[str]] = Field(default=UNSET, alias="InstanceTypes")
    """The instance types. We recommend that you specify at least three instance types. If you specify one or two
    instance types, or specify variations of a single instance type (for example, an m3.xlarge with and without instance
    storage), the returned placement score will always be low. If you specify InstanceTypes, you can't specify
    InstanceRequirementsWithMetadata."""

    target_capacity: int = Field(alias="TargetCapacity")
    """The target capacity."""

    target_capacity_unit_type: Optional[TargetCapacityUnitTypeTargetCapacitySpecificationOrStr] = Field(
        default=UNSET, alias="TargetCapacityUnitType"
    )
    """The unit for the target capacity."""

    single_availability_zone: Optional[bool] = Field(default=UNSET, alias="SingleAvailabilityZone")
    """Specify true so that the response returns a list of scored Availability Zones. Otherwise, the response returns a
    list of scored Regions. A list of scored Availability Zones is useful if you want to launch all of your Spot
    capacity into a single Availability Zone."""

    region_names: Optional[list[str]] = Field(default=UNSET, alias="RegionNames")
    """The Regions used to narrow down the list of Regions to be scored. Enter the Region code, for example,
    us-east-1."""

    instance_requirements_with_metadata: Optional[InstanceRequirementsWithMetadataRequest] = Field(
        default=UNSET, alias="InstanceRequirementsWithMetadata"
    )
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of items to return for this request. To get the next page of items, make another request with
    the token returned in the output. For more information, see Pagination."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token returned from a previous paginated request. Pagination continues from the end of the items returned by
    the previous request."""

    include_local_zones: Optional[bool] = Field(default=UNSET, alias="IncludeLocalZones")
    """Specify true so that the response returns scores that include Local Zones. Otherwise, the response ignores Local
    Zones. When you request regional scores, Local Zone capacity counts toward its parent Region."""


class ActionGetSpotPlacementScoresRequestDict(TypedDict):
    action: Literal["GetSpotPlacementScores"]
    version: Literal["2016-11-15"]
    instance_types: NotRequired[list[str]]
    target_capacity: int
    target_capacity_unit_type: NotRequired[TargetCapacityUnitTypeTargetCapacitySpecificationOrStr]
    single_availability_zone: NotRequired[bool]
    region_names: NotRequired[list[str]]
    instance_requirements_with_metadata: NotRequired[InstanceRequirementsWithMetadataRequestDict]
    dry_run: NotRequired[bool]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    include_local_zones: NotRequired[bool]
