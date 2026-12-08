from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .capacity_block import CapacityBlock, CapacityBlockDict
from .capacity_reservation_amazon_elastic_compute_cloud_operations_api import (
    CapacityReservationAmazonElasticComputeCloudOperationsApi,
    CapacityReservationAmazonElasticComputeCloudOperationsApiDict,
)


class PurchaseCapacityBlockResult(SdkBaseModel):
    capacity_reservation: Optional[CapacityReservationAmazonElasticComputeCloudOperationsApi] = Field(
        default=UNSET, alias="CapacityReservation"
    )
    capacity_blocks: Optional[list[CapacityBlock]] = Field(default=UNSET, alias="CapacityBlocks")
    """The Capacity Block."""


class PurchaseCapacityBlockResultDict(TypedDict):
    capacity_reservation: NotRequired[CapacityReservationAmazonElasticComputeCloudOperationsApiDict]
    capacity_blocks: NotRequired[list[CapacityBlockDict]]
