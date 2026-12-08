from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateAmazonElasticComputeCloudVpnGatewayApi(str, Enum):
    """The current state of the attachment."""

    ATTACHING = "attaching"
    ATTACHED = "attached"
    DETACHING = "detaching"
    DETACHED = "detached"

    __str__ = str.__str__


StateAmazonElasticComputeCloudVpnGatewayApiOrStr: TypeAlias = Annotated[
    StateAmazonElasticComputeCloudVpnGatewayApi | str, open_enum_validator(StateAmazonElasticComputeCloudVpnGatewayApi)
]
