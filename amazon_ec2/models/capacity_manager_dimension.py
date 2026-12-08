from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .capacity_manager_tag_dimension import CapacityManagerTagDimension, CapacityManagerTagDimensionDict
from .enums.reservation_end_date_type import ReservationEndDateTypeOrStr
from .enums.reservation_state import ReservationStateOrStr
from .enums.reservation_type_amazon_elastic_compute_cloud_operations_api import (
    ReservationTypeAmazonElasticComputeCloudOperationsApiOrStr,
)
from .enums.tenancy_capacity_manager_dimension import TenancyCapacityManagerDimensionOrStr


class CapacityManagerDimension(SdkBaseModel):
    resource_region: Optional[str] = Field(default=UNSET, alias="ResourceRegion")
    """The Amazon Web Services Region where the capacity resource is located."""

    availability_zone_id: Optional[str] = Field(default=UNSET, alias="AvailabilityZoneId")
    """The unique identifier of the Availability Zone where the capacity resource is located."""

    account_id: Optional[str] = Field(default=UNSET, alias="AccountId")
    """The Amazon Web Services account ID that owns the capacity resource."""

    account_name: Optional[str] = Field(default=UNSET, alias="AccountName")
    """The name of the Amazon Web Services account that owns the capacity resource. This dimension is only available
    when Organizations access is enabled for Capacity Manager."""

    instance_family: Optional[str] = Field(default=UNSET, alias="InstanceFamily")
    """The EC2 instance family of the capacity resource."""

    instance_type: Optional[str] = Field(default=UNSET, alias="InstanceType")
    """The specific EC2 instance type of the capacity resource."""

    instance_platform: Optional[str] = Field(default=UNSET, alias="InstancePlatform")
    """The platform or operating system of the instance."""

    reservation_arn: Optional[str] = Field(default=UNSET, alias="ReservationArn")
    """The Amazon Resource Name (ARN) of the capacity reservation. This provides a unique identifier that can be used
    across Amazon Web Services services to reference the specific reservation."""

    reservation_id: Optional[str] = Field(default=UNSET, alias="ReservationId")
    """The unique identifier of the capacity reservation."""

    reservation_type: Optional[ReservationTypeAmazonElasticComputeCloudOperationsApiOrStr] = Field(
        default=UNSET, alias="ReservationType"
    )
    """The type of capacity reservation."""

    reservation_create_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ReservationCreateTimestamp")
    """The timestamp when the capacity reservation was originally created, in milliseconds since epoch. This differs
    from the start timestamp as reservations can be created before they become active."""

    reservation_start_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ReservationStartTimestamp")
    """The timestamp when the capacity reservation becomes active and available for use, in milliseconds since epoch.
    This is when the reservation begins providing capacity."""

    reservation_end_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ReservationEndTimestamp")
    """The timestamp when the capacity reservation expires and is no longer available, in milliseconds since epoch.
    After this time, the reservation will not provide any capacity."""

    reservation_end_date_type: Optional[ReservationEndDateTypeOrStr] = Field(
        default=UNSET, alias="ReservationEndDateType"
    )
    """The type of end date for the capacity reservation. This indicates whether the reservation has a fixed end date,
    is open-ended, or follows a specific termination pattern."""

    tenancy: Optional[TenancyCapacityManagerDimensionOrStr] = Field(default=UNSET, alias="Tenancy")
    """The tenancy of the EC2 instances associated with this capacity dimension. Valid values are 'default' for shared
    tenancy, 'dedicated' for dedicated instances, or 'host' for dedicated hosts."""

    reservation_state: Optional[ReservationStateOrStr] = Field(default=UNSET, alias="ReservationState")
    """The current state of the capacity reservation."""

    reservation_instance_match_criteria: Optional[str] = Field(default=UNSET, alias="ReservationInstanceMatchCriteria")
    """The instance matching criteria for the capacity reservation, determining how instances are matched to the
    reservation."""

    reservation_unused_financial_owner: Optional[str] = Field(default=UNSET, alias="ReservationUnusedFinancialOwner")
    """The Amazon Web Services account ID that is financially responsible for unused capacity reservation costs."""

    tags: Optional[list[CapacityManagerTagDimension]] = Field(default=UNSET, alias="Tags")
    """The tags associated with the capacity resource, represented as key-value pairs. Only tags that have been
    activated for monitoring via UpdateCapacityManagerMonitoredTagKeys are included."""


class CapacityManagerDimensionDict(TypedDict):
    resource_region: NotRequired[str]
    availability_zone_id: NotRequired[str]
    account_id: NotRequired[str]
    account_name: NotRequired[str]
    instance_family: NotRequired[str]
    instance_type: NotRequired[str]
    instance_platform: NotRequired[str]
    reservation_arn: NotRequired[str]
    reservation_id: NotRequired[str]
    reservation_type: NotRequired[ReservationTypeAmazonElasticComputeCloudOperationsApiOrStr]
    reservation_create_timestamp: NotRequired[RFC3339DateTime]
    reservation_start_timestamp: NotRequired[RFC3339DateTime]
    reservation_end_timestamp: NotRequired[RFC3339DateTime]
    reservation_end_date_type: NotRequired[ReservationEndDateTypeOrStr]
    tenancy: NotRequired[TenancyCapacityManagerDimensionOrStr]
    reservation_state: NotRequired[ReservationStateOrStr]
    reservation_instance_match_criteria: NotRequired[str]
    reservation_unused_financial_owner: NotRequired[str]
    tags: NotRequired[list[CapacityManagerTagDimensionDict]]
