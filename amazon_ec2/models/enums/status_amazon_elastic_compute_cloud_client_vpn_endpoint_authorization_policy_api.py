from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonElasticComputeCloudClientVpnEndpointAuthorizationPolicyApi(str, Enum):
    """The current state of the authorization policy."""

    CREATING = "creating"
    UPDATING = "updating"
    ACTIVE = "active"
    FAILED = "failed"
    DELETING = "deleting"

    __str__ = str.__str__


StatusAmazonElasticComputeCloudClientVpnEndpointAuthorizationPolicyApiOrStr: TypeAlias = Annotated[
    StatusAmazonElasticComputeCloudClientVpnEndpointAuthorizationPolicyApi | str,
    open_enum_validator(StatusAmazonElasticComputeCloudClientVpnEndpointAuthorizationPolicyApi),
]
