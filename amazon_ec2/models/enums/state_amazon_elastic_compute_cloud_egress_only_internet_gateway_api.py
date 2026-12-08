from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateAmazonElasticComputeCloudEgressOnlyInternetGatewayApi(str, Enum):
    """The current state of the attachment. For an internet gateway, the state is available when attached to a VPC;
    otherwise, this value is not returned."""

    ATTACHING = "attaching"
    ATTACHED = "attached"
    DETACHING = "detaching"
    DETACHED = "detached"

    __str__ = str.__str__


StateAmazonElasticComputeCloudEgressOnlyInternetGatewayApiOrStr: TypeAlias = Annotated[
    StateAmazonElasticComputeCloudEgressOnlyInternetGatewayApi | str,
    open_enum_validator(StateAmazonElasticComputeCloudEgressOnlyInternetGatewayApi),
]
