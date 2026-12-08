from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateVpcBlockPublicAccessOptions(str, Enum):
    """The current state of VPC BPA."""

    DEFAULT_STATE = "default-state"
    UPDATE_IN_PROGRESS = "update-in-progress"
    UPDATE_COMPLETE = "update-complete"

    __str__ = str.__str__


StateVpcBlockPublicAccessOptionsOrStr: TypeAlias = Annotated[
    StateVpcBlockPublicAccessOptions | str, open_enum_validator(StateVpcBlockPublicAccessOptions)
]
