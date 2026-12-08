from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TenancyAmazonElasticComputeCloudCapacityReservationFleetApi(str, Enum):
    """The tenancy of the Capacity Reservation Fleet. Tenancies include: default - The Capacity Reservation Fleet is
    created on hardware that is shared with other Amazon Web Services accounts. dedicated - The Capacity Reservation
    Fleet is created on single-tenant hardware that is dedicated to a single Amazon Web Services account."""

    DEFAULT = "default"

    __str__ = str.__str__


TenancyAmazonElasticComputeCloudCapacityReservationFleetApiOrStr: TypeAlias = Annotated[
    TenancyAmazonElasticComputeCloudCapacityReservationFleetApi | str,
    open_enum_validator(TenancyAmazonElasticComputeCloudCapacityReservationFleetApi),
]
