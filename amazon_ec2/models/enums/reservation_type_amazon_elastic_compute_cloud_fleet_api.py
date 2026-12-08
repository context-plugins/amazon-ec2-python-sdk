from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ReservationTypeAmazonElasticComputeCloudFleetApi(str, Enum):
    ON_DEMAND_CAPACITY_RESERVATION = "on-demand-capacity-reservation"
    CAPACITY_BLOCK = "capacity-block"
    INTERRUPTIBLE_CAPACITY_RESERVATION = "interruptible-capacity-reservation"

    __str__ = str.__str__


ReservationTypeAmazonElasticComputeCloudFleetApiOrStr: TypeAlias = Annotated[
    ReservationTypeAmazonElasticComputeCloudFleetApi | str,
    open_enum_validator(ReservationTypeAmazonElasticComputeCloudFleetApi),
]
