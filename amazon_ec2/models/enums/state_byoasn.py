from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateByoasn(str, Enum):
    """The provisioning state of the BYOASN."""

    DEPROVISIONED = "deprovisioned"
    FAILED_DEPROVISION = "failed-deprovision"
    FAILED_PROVISION = "failed-provision"
    PENDING_DEPROVISION = "pending-deprovision"
    PENDING_PROVISION = "pending-provision"
    PROVISIONED = "provisioned"

    __str__ = str.__str__


StateByoasnOrStr: TypeAlias = Annotated[StateByoasn | str, open_enum_validator(StateByoasn)]
