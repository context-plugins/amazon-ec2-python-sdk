from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ReservationTypeAmazonElasticComputeCloudOperationsApi(str, Enum):
    """The type of capacity reservation."""

    CAPACITY_BLOCK = "capacity-block"
    ODCR = "odcr"

    __str__ = str.__str__


ReservationTypeAmazonElasticComputeCloudOperationsApiOrStr: TypeAlias = Annotated[
    ReservationTypeAmazonElasticComputeCloudOperationsApi | str,
    open_enum_validator(ReservationTypeAmazonElasticComputeCloudOperationsApi),
]
