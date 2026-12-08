from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateTransitGatewayAttachmentPropagation(str, Enum):
    """The state of the propagation route table."""

    ENABLING = "enabling"
    ENABLED = "enabled"
    DISABLING = "disabling"
    DISABLED = "disabled"

    __str__ = str.__str__


StateTransitGatewayAttachmentPropagationOrStr: TypeAlias = Annotated[
    StateTransitGatewayAttachmentPropagation | str, open_enum_validator(StateTransitGatewayAttachmentPropagation)
]
