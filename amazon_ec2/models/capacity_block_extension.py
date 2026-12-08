from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.capacity_block_extension_status import CapacityBlockExtensionStatusOrStr


class CapacityBlockExtension(SdkBaseModel):
    capacity_reservation_id: Optional[str] = Field(default=UNSET, alias="CapacityReservationId")
    """The reservation ID of the Capacity Block extension."""

    instance_type: Optional[str] = Field(default=UNSET, alias="InstanceType")
    """The instance type of the Capacity Block extension."""

    instance_count: Optional[int] = Field(default=UNSET, alias="InstanceCount")
    """The number of instances in the Capacity Block extension."""

    availability_zone: Optional[str] = Field(default=UNSET, alias="AvailabilityZone")
    """The Availability Zone of the Capacity Block extension."""

    availability_zone_id: Optional[str] = Field(default=UNSET, alias="AvailabilityZoneId")
    """The Availability Zone ID of the Capacity Block extension."""

    capacity_block_extension_offering_id: Optional[str] = Field(default=UNSET, alias="CapacityBlockExtensionOfferingId")
    """The ID of the Capacity Block extension offering."""

    capacity_block_extension_duration_hours: Optional[int] = Field(
        default=UNSET, alias="CapacityBlockExtensionDurationHours"
    )
    """The duration of the Capacity Block extension in hours."""

    capacity_block_extension_status: Optional[CapacityBlockExtensionStatusOrStr] = Field(
        default=UNSET, alias="CapacityBlockExtensionStatus"
    )
    """The status of the Capacity Block extension. A Capacity Block extension can have one of the following statuses:
    payment-pending - The Capacity Block extension payment is processing. If your payment can't be processed within 12
    hours, the Capacity Block extension is failed. payment-failed - Payment for the Capacity Block extension request was
    not successful. payment-succeeded - Payment for the Capacity Block extension request was successful. You receive an
    invoice that reflects the one-time upfront payment. In the invoice, you can associate the paid amount with the
    Capacity Block reservation ID."""

    capacity_block_extension_purchase_date: Optional[RFC3339DateTime] = Field(
        default=UNSET, alias="CapacityBlockExtensionPurchaseDate"
    )
    """The date when the Capacity Block extension was purchased."""

    capacity_block_extension_start_date: Optional[RFC3339DateTime] = Field(
        default=UNSET, alias="CapacityBlockExtensionStartDate"
    )
    """The start date of the Capacity Block extension."""

    capacity_block_extension_end_date: Optional[RFC3339DateTime] = Field(
        default=UNSET, alias="CapacityBlockExtensionEndDate"
    )
    """The end date of the Capacity Block extension."""

    upfront_fee: Optional[str] = Field(default=UNSET, alias="UpfrontFee")
    """The total price to be paid up front."""

    currency_code: Optional[str] = Field(default=UNSET, alias="CurrencyCode")
    """The currency of the payment for the Capacity Block extension."""

    zone_type: Optional[str] = Field(default=UNSET, alias="ZoneType")
    """The type of zone where the Capacity Block extension is located."""


class CapacityBlockExtensionDict(TypedDict):
    capacity_reservation_id: NotRequired[str]
    instance_type: NotRequired[str]
    instance_count: NotRequired[int]
    availability_zone: NotRequired[str]
    availability_zone_id: NotRequired[str]
    capacity_block_extension_offering_id: NotRequired[str]
    capacity_block_extension_duration_hours: NotRequired[int]
    capacity_block_extension_status: NotRequired[CapacityBlockExtensionStatusOrStr]
    capacity_block_extension_purchase_date: NotRequired[RFC3339DateTime]
    capacity_block_extension_start_date: NotRequired[RFC3339DateTime]
    capacity_block_extension_end_date: NotRequired[RFC3339DateTime]
    upfront_fee: NotRequired[str]
    currency_code: NotRequired[str]
    zone_type: NotRequired[str]
