from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateAdvertised(str, Enum):
    """The state of the BYOIP CIDR. Possible values: advertised - The CIDR is being advertised. deprovisioned - The CIDR
    has been deprovisioned. failed-deprovision - Deprovisioning failed. failed-provision - Provisioning failed.
    pending-deprovision - Deprovisioning is in progress. pending-provision - Provisioning is in progress. provisioned -
    The CIDR is provisioned. provisioned-not-publicly-advertisable - The CIDR is provisioned but not publicly
    advertisable."""

    ADVERTISED = "advertised"
    DEPROVISIONED = "deprovisioned"
    FAILED_DEPROVISION = "failed-deprovision"
    FAILED_PROVISION = "failed-provision"
    PENDING_ADVERTISING = "pending-advertising"
    PENDING_DEPROVISION = "pending-deprovision"
    PENDING_PROVISION = "pending-provision"
    PENDING_WITHDRAWAL = "pending-withdrawal"
    PROVISIONED = "provisioned"
    PROVISIONED_NOT_PUBLICLY_ADVERTISABLE = "provisioned-not-publicly-advertisable"

    __str__ = str.__str__


StateAdvertisedOrStr: TypeAlias = Annotated[StateAdvertised | str, open_enum_validator(StateAdvertised)]
