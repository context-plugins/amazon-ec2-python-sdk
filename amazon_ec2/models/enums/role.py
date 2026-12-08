from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Role(str, Enum):
    """Specify one of the following: odcr-owner - If you are the Capacity Reservation owner, specify this value to view
    requests that you have initiated. Not supported with the requested-by filter. unused-reservation-billing-owner - If
    you are the consumer account, specify this value to view requests that have been sent to you. Not supported with the
    unused-reservation-billing-owner filter."""

    ODCR_OWNER = "odcr-owner"
    UNUSED_RESERVATION_BILLING_OWNER = "unused-reservation-billing-owner"

    __str__ = str.__str__


RoleOrStr: TypeAlias = Annotated[Role | str, open_enum_validator(Role)]
