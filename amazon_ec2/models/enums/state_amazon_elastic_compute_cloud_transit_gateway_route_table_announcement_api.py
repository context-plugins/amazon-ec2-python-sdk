from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateAmazonElasticComputeCloudTransitGatewayRouteTableAnnouncementApi(str, Enum):
    """The state of the transit gateway announcement."""

    AVAILABLE = "available"
    PENDING = "pending"
    FAILING = "failing"
    FAILED = "failed"
    DELETING = "deleting"
    DELETED = "deleted"

    __str__ = str.__str__


StateAmazonElasticComputeCloudTransitGatewayRouteTableAnnouncementApiOrStr: TypeAlias = Annotated[
    StateAmazonElasticComputeCloudTransitGatewayRouteTableAnnouncementApi | str,
    open_enum_validator(StateAmazonElasticComputeCloudTransitGatewayRouteTableAnnouncementApi),
]
