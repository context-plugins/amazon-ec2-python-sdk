from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_amazon_elastic_compute_cloud_reserved_instances_listing_api import (
    StatusAmazonElasticComputeCloudReservedInstancesListingApiOrStr,
)
from .instance_count import InstanceCount, InstanceCountDict
from .price_schedule import PriceSchedule, PriceScheduleDict
from .tag_model import TagModel, TagModelDict


class ReservedInstancesListing(SdkBaseModel):
    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive key supplied by the client to ensure that the request is idempotent. For more
    information, see Ensuring Idempotency."""

    create_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreateDate")
    """The time the listing was created."""

    instance_counts: Optional[list[InstanceCount]] = Field(default=UNSET, alias="InstanceCounts")
    """The number of instances in this state."""

    price_schedules: Optional[list[PriceSchedule]] = Field(default=UNSET, alias="PriceSchedules")
    """The price of the Reserved Instance listing."""

    reserved_instances_id: Optional[str] = Field(default=UNSET, alias="ReservedInstancesId")
    """The ID of the Reserved Instance."""

    reserved_instances_listing_id: Optional[str] = Field(default=UNSET, alias="ReservedInstancesListingId")
    """The ID of the Reserved Instance listing."""

    status: Optional[StatusAmazonElasticComputeCloudReservedInstancesListingApiOrStr] = Field(
        default=UNSET, alias="Status"
    )
    """The status of the Reserved Instance listing."""

    status_message: Optional[str] = Field(default=UNSET, alias="StatusMessage")
    """The reason for the current status of the Reserved Instance listing. The response can be blank."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """Any tags assigned to the resource."""

    update_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="UpdateDate")
    """The last modified timestamp of the listing."""


class ReservedInstancesListingDict(TypedDict):
    client_token: NotRequired[str]
    create_date: NotRequired[RFC3339DateTime]
    instance_counts: NotRequired[list[InstanceCountDict]]
    price_schedules: NotRequired[list[PriceScheduleDict]]
    reserved_instances_id: NotRequired[str]
    reserved_instances_listing_id: NotRequired[str]
    status: NotRequired[StatusAmazonElasticComputeCloudReservedInstancesListingApiOrStr]
    status_message: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
    update_date: NotRequired[RFC3339DateTime]
