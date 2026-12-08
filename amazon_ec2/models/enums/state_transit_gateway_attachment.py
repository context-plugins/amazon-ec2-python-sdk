from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateTransitGatewayAttachment(str, Enum):
    """The attachment state. Note that the initiating state has been deprecated."""

    INITIATING = "initiating"
    INITIATING_REQUEST = "initiatingRequest"
    PENDING_ACCEPTANCE = "pendingAcceptance"
    ROLLING_BACK = "rollingBack"
    PENDING = "pending"
    AVAILABLE = "available"
    MODIFYING = "modifying"
    DELETING = "deleting"
    DELETED = "deleted"
    FAILED = "failed"
    REJECTED = "rejected"
    REJECTING = "rejecting"
    FAILING = "failing"

    __str__ = str.__str__


StateTransitGatewayAttachmentOrStr: TypeAlias = Annotated[
    StateTransitGatewayAttachment | str, open_enum_validator(StateTransitGatewayAttachment)
]
