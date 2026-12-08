from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LatestDeliveryStatus(str, Enum):
    """The status of the most recent export delivery."""

    PENDING = "pending"
    IN_PROGRESS = "in-progress"
    DELIVERED = "delivered"
    FAILED = "failed"

    __str__ = str.__str__


LatestDeliveryStatusOrStr: TypeAlias = Annotated[LatestDeliveryStatus | str, open_enum_validator(LatestDeliveryStatus)]
