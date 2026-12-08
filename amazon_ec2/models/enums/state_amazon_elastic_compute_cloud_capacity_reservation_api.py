from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateAmazonElasticComputeCloudCapacityReservationApi(str, Enum):
    """The current state of the Capacity Reservation. A Capacity Reservation can be in one of the following states:
    active - The capacity is available for use. expired - The Capacity Reservation expired automatically at the date and
    time specified in your reservation request. The reserved capacity is no longer available for your use. cancelled -
    The Capacity Reservation was canceled. The reserved capacity is no longer available for your use. pending - The
    Capacity Reservation request was successful but the capacity provisioning is still pending. failed - The Capacity
    Reservation request has failed. A"""

    ACTIVE = "active"
    EXPIRED = "expired"
    CANCELLED = "cancelled"
    PENDING = "pending"
    FAILED = "failed"
    SCHEDULED = "scheduled"
    PAYMENT_PENDING = "payment-pending"
    PAYMENT_FAILED = "payment-failed"
    ASSESSING = "assessing"
    DELAYED = "delayed"
    UNSUPPORTED = "unsupported"
    CANCELLING = "cancelling"
    UNAVAILABLE = "unavailable"

    __str__ = str.__str__


StateAmazonElasticComputeCloudCapacityReservationApiOrStr: TypeAlias = Annotated[
    StateAmazonElasticComputeCloudCapacityReservationApi | str,
    open_enum_validator(StateAmazonElasticComputeCloudCapacityReservationApi),
]
