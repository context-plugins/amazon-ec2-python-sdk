from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class HttpEndpointAmazonElasticComputeCloudOperationsApi(str, Enum):
    """Indicates whether the IMDS endpoint for an instance is enabled or disabled. When disabled, the instance metadata
    can't be accessed."""

    DISABLED = "disabled"
    ENABLED = "enabled"

    __str__ = str.__str__


HttpEndpointAmazonElasticComputeCloudOperationsApiOrStr: TypeAlias = Annotated[
    HttpEndpointAmazonElasticComputeCloudOperationsApi | str,
    open_enum_validator(HttpEndpointAmazonElasticComputeCloudOperationsApi),
]
