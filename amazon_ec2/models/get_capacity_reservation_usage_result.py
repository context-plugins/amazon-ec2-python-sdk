from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state_active import StateActiveOrStr
from .instance_usage import InstanceUsage, InstanceUsageDict
from .interruptible_capacity_allocation_amazon_elastic_compute_cloud_operations_api import (
    InterruptibleCapacityAllocationAmazonElasticComputeCloudOperationsApi,
    InterruptibleCapacityAllocationAmazonElasticComputeCloudOperationsApiDict,
)
from .interruption_info import InterruptionInfo, InterruptionInfoDict


class GetCapacityReservationUsageResult(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""

    capacity_reservation_id: Optional[str] = Field(default=UNSET, alias="CapacityReservationId")
    """The ID of the Capacity Reservation."""

    instance_type: Optional[str] = Field(default=UNSET, alias="InstanceType")
    """The type of instance for which the Capacity Reservation reserves capacity."""

    total_instance_count: Optional[int] = Field(default=UNSET, alias="TotalInstanceCount")
    """The number of instances for which the Capacity Reservation reserves capacity."""

    available_instance_count: Optional[int] = Field(default=UNSET, alias="AvailableInstanceCount")
    """The remaining capacity. Indicates the number of instances that can be launched in the Capacity Reservation."""

    state: Optional[StateActiveOrStr] = Field(default=UNSET, alias="State")
    """The current state of the Capacity Reservation. A Capacity Reservation can be in one of the following states:
    active - The capacity is available for use. expired - The Capacity Reservation expired automatically at the date and
    time specified in your reservation request. The reserved capacity is no longer available for your use. cancelled -
    The Capacity Reservation was canceled. The reserved capacity is no longer available for your use. pending - The
    Capacity Reservation request was successful but the capacity provisioning is still pending. failed - The Capacity
    Reservation request has failed. A"""

    instance_usages: Optional[list[InstanceUsage]] = Field(default=UNSET, alias="InstanceUsages")
    """Information about the Capacity Reservation usage."""

    interruptible: Optional[bool] = Field(default=UNSET, alias="Interruptible")
    """Indicates whether the Capacity Reservation is interruptible, meaning instances may be terminated when the owner
    reclaims capacity."""

    interruptible_capacity_allocation: Optional[
        InterruptibleCapacityAllocationAmazonElasticComputeCloudOperationsApi
    ] = Field(default=UNSET, alias="InterruptibleCapacityAllocation")
    interruption_info: Optional[InterruptionInfo] = Field(default=UNSET, alias="InterruptionInfo")


class GetCapacityReservationUsageResultDict(TypedDict):
    next_token: NotRequired[str]
    capacity_reservation_id: NotRequired[str]
    instance_type: NotRequired[str]
    total_instance_count: NotRequired[int]
    available_instance_count: NotRequired[int]
    state: NotRequired[StateActiveOrStr]
    instance_usages: NotRequired[list[InstanceUsageDict]]
    interruptible: NotRequired[bool]
    interruptible_capacity_allocation: NotRequired[
        InterruptibleCapacityAllocationAmazonElasticComputeCloudOperationsApiDict
    ]
    interruption_info: NotRequired[InterruptionInfoDict]
