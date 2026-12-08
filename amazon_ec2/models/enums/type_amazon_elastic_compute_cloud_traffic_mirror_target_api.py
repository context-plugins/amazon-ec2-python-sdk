from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAmazonElasticComputeCloudTrafficMirrorTargetApi(str, Enum):
    """The type of Traffic Mirror target."""

    NETWORK_INTERFACE = "network-interface"
    NETWORK_LOAD_BALANCER = "network-load-balancer"
    GATEWAY_LOAD_BALANCER_ENDPOINT = "gateway-load-balancer-endpoint"

    __str__ = str.__str__


TypeAmazonElasticComputeCloudTrafficMirrorTargetApiOrStr: TypeAlias = Annotated[
    TypeAmazonElasticComputeCloudTrafficMirrorTargetApi | str,
    open_enum_validator(TypeAmazonElasticComputeCloudTrafficMirrorTargetApi),
]
