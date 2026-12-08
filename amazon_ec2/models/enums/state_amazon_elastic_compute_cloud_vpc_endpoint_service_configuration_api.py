from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateAmazonElasticComputeCloudVpcEndpointServiceConfigurationApi(str, Enum):
    """The verification state of the VPC endpoint service. Consumers of the endpoint service can use the private name
    only when the state is verified."""

    PENDING_VERIFICATION = "pendingVerification"
    VERIFIED = "verified"
    FAILED = "failed"

    __str__ = str.__str__


StateAmazonElasticComputeCloudVpcEndpointServiceConfigurationApiOrStr: TypeAlias = Annotated[
    StateAmazonElasticComputeCloudVpcEndpointServiceConfigurationApi | str,
    open_enum_validator(StateAmazonElasticComputeCloudVpcEndpointServiceConfigurationApi),
]
