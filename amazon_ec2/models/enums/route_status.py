from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RouteStatus(str, Enum):
    """The current status of the route in the routing database. Values are in-rib or in-fib depending on if the routes
    are in the RIB or the FIB database. The Routing Information Base (RIB) serves as a database that stores all the
    routing information and network topology data collected by a router or routing system, such as routes learned from
    BGP peers. The RIB is constantly updated as new routing information is received or existing routes change. This
    ensures that the route server always has the most current view of the network topology and can make optimal routing
    decisions. The Forwarding Informa"""

    IN_RIB = "in-rib"
    IN_FIB = "in-fib"

    __str__ = str.__str__


RouteStatusOrStr: TypeAlias = Annotated[RouteStatus | str, open_enum_validator(RouteStatus)]
