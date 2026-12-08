from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ProtocolAmazonElasticComputeCloudNetworkInsightsAccessScopeApi(str, Enum):
    TCP = "tcp"
    UDP = "udp"

    __str__ = str.__str__


ProtocolAmazonElasticComputeCloudNetworkInsightsAccessScopeApiOrStr: TypeAlias = Annotated[
    ProtocolAmazonElasticComputeCloudNetworkInsightsAccessScopeApi | str,
    open_enum_validator(ProtocolAmazonElasticComputeCloudNetworkInsightsAccessScopeApi),
]
