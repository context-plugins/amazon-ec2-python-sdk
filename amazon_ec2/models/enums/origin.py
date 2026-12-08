from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Origin(str, Enum):
    """Describes how the route was created. CreateRouteTable - The route was automatically created when the route table
    was created. CreateRoute - The route was manually added to the route table. EnableVgwRoutePropagation - The route
    was propagated by route propagation. Advertisement - The route was created dynamically by Amazon VPC Route
    Server."""

    CREATE_ROUTE_TABLE = "CreateRouteTable"
    CREATE_ROUTE = "CreateRoute"
    ENABLE_VGW_ROUTE_PROPAGATION = "EnableVgwRoutePropagation"
    ADVERTISEMENT = "Advertisement"

    __str__ = str.__str__


OriginOrStr: TypeAlias = Annotated[Origin | str, open_enum_validator(Origin)]
