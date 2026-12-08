from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ReservationTypeAmazonElasticComputeCloudSubnetCidrReservationApi(str, Enum):
    """The type of reservation. The reservation type determines how the reserved IP addresses are assigned to resources.
    prefix - Amazon Web Services assigns the reserved IP addresses to network interfaces. explicit - You assign the
    reserved IP addresses to network interfaces."""

    PREFIX = "prefix"
    EXPLICIT = "explicit"

    __str__ = str.__str__


ReservationTypeAmazonElasticComputeCloudSubnetCidrReservationApiOrStr: TypeAlias = Annotated[
    ReservationTypeAmazonElasticComputeCloudSubnetCidrReservationApi | str,
    open_enum_validator(ReservationTypeAmazonElasticComputeCloudSubnetCidrReservationApi),
]
