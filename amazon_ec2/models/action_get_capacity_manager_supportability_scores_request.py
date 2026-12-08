from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.capacity_unit import CapacityUnitOrStr
from .enums.market_type_amazon_elastic_compute_cloud_operations_api import (
    MarketTypeAmazonElasticComputeCloudOperationsApiOrStr,
)
from .instance_requirements_with_metadata_request import (
    InstanceRequirementsWithMetadataRequest,
    InstanceRequirementsWithMetadataRequestDict,
)


class ActionGetCapacityManagerSupportabilityScoresRequest(SdkBaseModel):
    action: Literal["GetCapacityManagerSupportabilityScores"] = Field(
        default="GetCapacityManagerSupportabilityScores", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    market_type: MarketTypeAmazonElasticComputeCloudOperationsApiOrStr = Field(alias="MarketType")
    """The capacity market to score."""

    capacity_amount: int = Field(alias="CapacityAmount")
    """The amount of capacity that you need, in the unit that you specify for CapacityUnit. Each score is relative to
    this amount."""

    capacity_unit: CapacityUnitOrStr = Field(alias="CapacityUnit")
    """The unit for CapacityAmount."""

    capacity_availability_zone_ids: list[str] = Field(alias="CapacityAvailabilityZoneIds")
    """The IDs of the Availability Zones to score, such as use1-az1. You can specify Availability Zones in different
    Regions. You can specify up to 10 Availability Zones."""

    instance_types: Optional[list[str]] = Field(default=UNSET, alias="InstanceTypes")
    """The instance types to score. You can specify up to 50 instance types. Specify either InstanceTypes or
    InstanceRequirementsWithMetadata, but not both."""

    instance_requirements_with_metadata: Optional[InstanceRequirementsWithMetadataRequest] = Field(
        default=UNSET, alias="InstanceRequirementsWithMetadata"
    )
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionGetCapacityManagerSupportabilityScoresRequestDict(TypedDict):
    action: Literal["GetCapacityManagerSupportabilityScores"]
    version: Literal["2016-11-15"]
    market_type: MarketTypeAmazonElasticComputeCloudOperationsApiOrStr
    capacity_amount: int
    capacity_unit: CapacityUnitOrStr
    capacity_availability_zone_ids: list[str]
    instance_types: NotRequired[list[str]]
    instance_requirements_with_metadata: NotRequired[InstanceRequirementsWithMetadataRequestDict]
    dry_run: NotRequired[bool]
