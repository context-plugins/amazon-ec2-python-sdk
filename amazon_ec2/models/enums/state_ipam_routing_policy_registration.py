from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateIpamRoutingPolicyRegistration(str, Enum):
    """The state of the routing policy registration. Valid values: pending-activate | activate-failed |
    create-in-progress | create-complete | update-in-progress | update-complete | delete-in-progress |
    delete-complete."""

    PENDING_ACTIVATE = "pending-activate"
    ACTIVATE_FAILED = "activate-failed"
    CREATE_IN_PROGRESS = "create-in-progress"
    CREATE_COMPLETE = "create-complete"
    UPDATE_IN_PROGRESS = "update-in-progress"
    UPDATE_COMPLETE = "update-complete"
    DELETE_IN_PROGRESS = "delete-in-progress"
    DELETE_COMPLETE = "delete-complete"

    __str__ = str.__str__


StateIpamRoutingPolicyRegistrationOrStr: TypeAlias = Annotated[
    StateIpamRoutingPolicyRegistration | str, open_enum_validator(StateIpamRoutingPolicyRegistration)
]
