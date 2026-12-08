from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ProtocolAmazonElasticComputeCloudNetworkInsightsPathApi(str, Enum):
    """The protocol."""

    TCP = "tcp"
    UDP = "udp"

    __str__ = str.__str__


ProtocolAmazonElasticComputeCloudNetworkInsightsPathApiOrStr: TypeAlias = Annotated[
    ProtocolAmazonElasticComputeCloudNetworkInsightsPathApi | str,
    open_enum_validator(ProtocolAmazonElasticComputeCloudNetworkInsightsPathApi),
]
