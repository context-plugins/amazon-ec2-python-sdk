from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ExcessCapacityTerminationPolicy(str, Enum):
    """Indicates whether running instances should be terminated if the total target capacity of the EC2 Fleet is
    decreased below the current size of the EC2 Fleet. Supported only for fleets of type maintain."""

    NO_TERMINATION = "no-termination"
    TERMINATION = "termination"

    __str__ = str.__str__


ExcessCapacityTerminationPolicyOrStr: TypeAlias = Annotated[
    ExcessCapacityTerminationPolicy | str, open_enum_validator(ExcessCapacityTerminationPolicy)
]
