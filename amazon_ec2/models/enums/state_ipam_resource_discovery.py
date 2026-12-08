from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateIpamResourceDiscovery(str, Enum):
    """The lifecycle state of the resource discovery. create-in-progress - Resource discovery is being created.
    create-complete - Resource discovery creation is complete. create-failed - Resource discovery creation has failed.
    modify-in-progress - Resource discovery is being modified. modify-complete - Resource discovery modification is
    complete. modify-failed - Resource discovery modification has failed. delete-in-progress - Resource discovery is
    being deleted. delete-complete - Resource discovery deletion is complete. delete-failed - Resource discovery
    deletion has failed. isolate-in-progress - Ama"""

    CREATE_IN_PROGRESS = "create-in-progress"
    CREATE_COMPLETE = "create-complete"
    CREATE_FAILED = "create-failed"
    MODIFY_IN_PROGRESS = "modify-in-progress"
    MODIFY_COMPLETE = "modify-complete"
    MODIFY_FAILED = "modify-failed"
    DELETE_IN_PROGRESS = "delete-in-progress"
    DELETE_COMPLETE = "delete-complete"
    DELETE_FAILED = "delete-failed"
    ISOLATE_IN_PROGRESS = "isolate-in-progress"
    ISOLATE_COMPLETE = "isolate-complete"
    RESTORE_IN_PROGRESS = "restore-in-progress"

    __str__ = str.__str__


StateIpamResourceDiscoveryOrStr: TypeAlias = Annotated[
    StateIpamResourceDiscovery | str, open_enum_validator(StateIpamResourceDiscovery)
]
