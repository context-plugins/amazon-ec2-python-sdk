from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ProtocolAmazonElasticComputeCloudVerifiedAccessEndpointApi(str, Enum):
    """The protocol."""

    HTTP = "http"
    HTTPS = "https"
    TCP = "tcp"

    __str__ = str.__str__


ProtocolAmazonElasticComputeCloudVerifiedAccessEndpointApiOrStr: TypeAlias = Annotated[
    ProtocolAmazonElasticComputeCloudVerifiedAccessEndpointApi | str,
    open_enum_validator(ProtocolAmazonElasticComputeCloudVerifiedAccessEndpointApi),
]
