from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateIpamRoutingPolicyRegistrationDelta(str, Enum):
    """The state of the delta. Valid values: pending | published | failed."""

    PENDING = "pending"
    PUBLISHED = "published"
    FAILED = "failed"

    __str__ = str.__str__


StateIpamRoutingPolicyRegistrationDeltaOrStr: TypeAlias = Annotated[
    StateIpamRoutingPolicyRegistrationDelta | str, open_enum_validator(StateIpamRoutingPolicyRegistrationDelta)
]
