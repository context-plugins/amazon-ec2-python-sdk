from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.tenancy_amazon_elastic_compute_cloud_operations_api import (
    TenancyAmazonElasticComputeCloudOperationsApiOrStr,
)


class CapacityBlockExtensionOffering(SdkBaseModel):
    capacity_block_extension_offering_id: Optional[str] = Field(default=UNSET, alias="CapacityBlockExtensionOfferingId")
    """The ID of the Capacity Block extension offering."""

    instance_type: Optional[str] = Field(default=UNSET, alias="InstanceType")
    """The instance type of the Capacity Block that will be extended."""

    instance_count: Optional[int] = Field(default=UNSET, alias="InstanceCount")
    """The number of instances in the Capacity Block extension offering."""

    availability_zone: Optional[str] = Field(default=UNSET, alias="AvailabilityZone")
    """The Availability Zone of the Capacity Block that will be extended."""

    availability_zone_id: Optional[str] = Field(default=UNSET, alias="AvailabilityZoneId")
    """The Availability Zone ID of the Capacity Block that will be extended."""

    start_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartDate")
    """The start date of the Capacity Block that will be extended."""

    capacity_block_extension_start_date: Optional[RFC3339DateTime] = Field(
        default=UNSET, alias="CapacityBlockExtensionStartDate"
    )
    """The date and time at which the Capacity Block extension will start. This date is also the same as the end date of
    the Capacity Block that will be extended."""

    capacity_block_extension_end_date: Optional[RFC3339DateTime] = Field(
        default=UNSET, alias="CapacityBlockExtensionEndDate"
    )
    """The date and time at which the Capacity Block extension expires. When a Capacity Block expires, the reserved
    capacity is released and you can no longer launch instances into it. The Capacity Block's state changes to expired
    when it reaches its end date"""

    capacity_block_extension_duration_hours: Optional[int] = Field(
        default=UNSET, alias="CapacityBlockExtensionDurationHours"
    )
    """The amount of time of the Capacity Block extension offering in hours."""

    upfront_fee: Optional[str] = Field(default=UNSET, alias="UpfrontFee")
    """The total price of the Capacity Block extension offering, to be paid up front."""

    currency_code: Optional[str] = Field(default=UNSET, alias="CurrencyCode")
    """The currency of the payment for the Capacity Block extension offering."""

    tenancy: Optional[TenancyAmazonElasticComputeCloudOperationsApiOrStr] = Field(default=UNSET, alias="Tenancy")
    """Indicates the tenancy of the Capacity Block extension offering. A Capacity Block can have one of the following
    tenancy settings: default - The Capacity Block is created on hardware that is shared with other Amazon Web Services
    accounts. dedicated - The Capacity Block is created on single-tenant hardware that is dedicated to a single Amazon
    Web Services account."""

    zone_type: Optional[str] = Field(default=UNSET, alias="ZoneType")
    """The type of zone where the Capacity Block extension offering is available."""


class CapacityBlockExtensionOfferingDict(TypedDict):
    capacity_block_extension_offering_id: NotRequired[str]
    instance_type: NotRequired[str]
    instance_count: NotRequired[int]
    availability_zone: NotRequired[str]
    availability_zone_id: NotRequired[str]
    start_date: NotRequired[RFC3339DateTime]
    capacity_block_extension_start_date: NotRequired[RFC3339DateTime]
    capacity_block_extension_end_date: NotRequired[RFC3339DateTime]
    capacity_block_extension_duration_hours: NotRequired[int]
    upfront_fee: NotRequired[str]
    currency_code: NotRequired[str]
    tenancy: NotRequired[TenancyAmazonElasticComputeCloudOperationsApiOrStr]
    zone_type: NotRequired[str]
