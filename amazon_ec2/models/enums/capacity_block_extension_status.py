from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CapacityBlockExtensionStatus(str, Enum):
    """The status of the Capacity Block extension. A Capacity Block extension can have one of the following statuses:
    payment-pending - The Capacity Block extension payment is processing. If your payment can't be processed within 12
    hours, the Capacity Block extension is failed. payment-failed - Payment for the Capacity Block extension request was
    not successful. payment-succeeded - Payment for the Capacity Block extension request was successful. You receive an
    invoice that reflects the one-time upfront payment. In the invoice, you can associate the paid amount with the
    Capacity Block reservation ID."""

    PAYMENT_PENDING = "payment-pending"
    PAYMENT_FAILED = "payment-failed"
    PAYMENT_SUCCEEDED = "payment-succeeded"

    __str__ = str.__str__


CapacityBlockExtensionStatusOrStr: TypeAlias = Annotated[
    CapacityBlockExtensionStatus | str, open_enum_validator(CapacityBlockExtensionStatus)
]
