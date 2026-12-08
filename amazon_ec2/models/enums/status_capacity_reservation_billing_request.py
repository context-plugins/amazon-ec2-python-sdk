from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusCapacityReservationBillingRequest(str, Enum):
    """The status of the request. For more information, see View billing assignment requests for a shared Amazon EC2
    Capacity Reservation."""

    PENDING = "pending"
    ACCEPTED = "accepted"
    REJECTED = "rejected"
    CANCELLED = "cancelled"
    REVOKED = "revoked"
    EXPIRED = "expired"

    __str__ = str.__str__


StatusCapacityReservationBillingRequestOrStr: TypeAlias = Annotated[
    StatusCapacityReservationBillingRequest | str, open_enum_validator(StatusCapacityReservationBillingRequest)
]
