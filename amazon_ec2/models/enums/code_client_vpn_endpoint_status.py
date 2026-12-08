from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CodeClientVpnEndpointStatus(str, Enum):
    """The state of the Client VPN endpoint. Possible states include: pending-associate - The Client VPN endpoint has
    been created but no target networks have been associated. The Client VPN endpoint cannot accept connections.
    available - The Client VPN endpoint has been created and a target network has been associated. The Client VPN
    endpoint can accept connections. deleting - The Client VPN endpoint is being deleted. The Client VPN endpoint cannot
    accept connections. deleted - The Client VPN endpoint has been deleted. The Client VPN endpoint cannot accept
    connections. pending - The Client VPN endpo"""

    PENDING_ASSOCIATE = "pending-associate"
    AVAILABLE = "available"
    DELETING = "deleting"
    DELETED = "deleted"
    PENDING = "pending"

    __str__ = str.__str__


CodeClientVpnEndpointStatusOrStr: TypeAlias = Annotated[
    CodeClientVpnEndpointStatus | str, open_enum_validator(CodeClientVpnEndpointStatus)
]
