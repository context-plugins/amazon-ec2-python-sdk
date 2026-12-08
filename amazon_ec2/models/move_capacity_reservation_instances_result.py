from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .capacity_reservation_amazon_elastic_compute_cloud_operations_api import (
    CapacityReservationAmazonElasticComputeCloudOperationsApi,
    CapacityReservationAmazonElasticComputeCloudOperationsApiDict,
)


class MoveCapacityReservationInstancesResult(SdkBaseModel):
    source_capacity_reservation: Optional[CapacityReservationAmazonElasticComputeCloudOperationsApi] = Field(
        default=UNSET, alias="SourceCapacityReservation"
    )
    destination_capacity_reservation: Optional[CapacityReservationAmazonElasticComputeCloudOperationsApi] = Field(
        default=UNSET, alias="DestinationCapacityReservation"
    )
    instance_count: Optional[int] = Field(default=UNSET, alias="InstanceCount")
    """The number of instances that were moved from the source Capacity Reservation to the destination Capacity
    Reservation."""


class MoveCapacityReservationInstancesResultDict(TypedDict):
    source_capacity_reservation: NotRequired[CapacityReservationAmazonElasticComputeCloudOperationsApiDict]
    destination_capacity_reservation: NotRequired[CapacityReservationAmazonElasticComputeCloudOperationsApiDict]
    instance_count: NotRequired[int]
