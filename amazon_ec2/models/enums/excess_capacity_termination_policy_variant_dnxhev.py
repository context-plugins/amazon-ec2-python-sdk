from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ExcessCapacityTerminationPolicyVariantDnxhev(str, Enum):
    """Indicates whether running instances should be terminated if the target capacity of the Spot Fleet request is
    decreased below the current size of the Spot Fleet. Supported only for fleets of type maintain."""

    NO_TERMINATION = "noTermination"
    DEFAULT = "default"

    __str__ = str.__str__


ExcessCapacityTerminationPolicyVariantDnxhevOrStr: TypeAlias = Annotated[
    ExcessCapacityTerminationPolicyVariantDnxhev | str,
    open_enum_validator(ExcessCapacityTerminationPolicyVariantDnxhev),
]
