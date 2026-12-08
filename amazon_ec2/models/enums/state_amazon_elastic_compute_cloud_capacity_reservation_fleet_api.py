from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateAmazonElasticComputeCloudCapacityReservationFleetApi(str, Enum):
    """The state of the Capacity Reservation Fleet. Possible states include: submitted - The Capacity Reservation Fleet
    request has been submitted and Amazon Elastic Compute Cloud is preparing to create the Capacity Reservations.
    modifying - The Capacity Reservation Fleet is being modified. The Fleet remains in this state until the modification
    is complete. active - The Capacity Reservation Fleet has fulfilled its total target capacity and it is attempting to
    maintain this capacity. The Fleet remains in this state until it is modified or deleted. partially_fulfilled - The
    Capacity Reservation Fleet h"""

    SUBMITTED = "submitted"
    MODIFYING = "modifying"
    ACTIVE = "active"
    PARTIALLY_FULFILLED = "partially_fulfilled"
    EXPIRING = "expiring"
    EXPIRED = "expired"
    CANCELLING = "cancelling"
    CANCELLED = "cancelled"
    FAILED = "failed"

    __str__ = str.__str__


StateAmazonElasticComputeCloudCapacityReservationFleetApiOrStr: TypeAlias = Annotated[
    StateAmazonElasticComputeCloudCapacityReservationFleetApi | str,
    open_enum_validator(StateAmazonElasticComputeCloudCapacityReservationFleetApi),
]
