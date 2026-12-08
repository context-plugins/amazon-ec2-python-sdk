from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateIpamPoolCidr(str, Enum):
    """The state of the CIDR."""

    PENDING_PROVISION = "pending-provision"
    PROVISIONED = "provisioned"
    FAILED_PROVISION = "failed-provision"
    PENDING_DEPROVISION = "pending-deprovision"
    DEPROVISIONED = "deprovisioned"
    FAILED_DEPROVISION = "failed-deprovision"
    PENDING_IMPORT = "pending-import"
    FAILED_IMPORT = "failed-import"

    __str__ = str.__str__


StateIpamPoolCidrOrStr: TypeAlias = Annotated[StateIpamPoolCidr | str, open_enum_validator(StateIpamPoolCidr)]
