from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateAmazonElasticComputeCloudIpamRoutingPolicyRegistrationApi(str, Enum):
    """The state of the delta. Valid values: pending | published | failed."""

    PENDING = "pending"
    PUBLISHED = "published"
    FAILED = "failed"

    __str__ = str.__str__


StateAmazonElasticComputeCloudIpamRoutingPolicyRegistrationApiOrStr: TypeAlias = Annotated[
    StateAmazonElasticComputeCloudIpamRoutingPolicyRegistrationApi | str,
    open_enum_validator(StateAmazonElasticComputeCloudIpamRoutingPolicyRegistrationApi),
]
