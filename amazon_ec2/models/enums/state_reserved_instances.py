from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateReservedInstances(str, Enum):
    """The state of the Reserved Instance purchase."""

    PAYMENT_PENDING = "payment-pending"
    ACTIVE = "active"
    PAYMENT_FAILED = "payment-failed"
    RETIRED = "retired"
    QUEUED = "queued"
    QUEUED_DELETED = "queued-deleted"

    __str__ = str.__str__


StateReservedInstancesOrStr: TypeAlias = Annotated[
    StateReservedInstances | str, open_enum_validator(StateReservedInstances)
]
