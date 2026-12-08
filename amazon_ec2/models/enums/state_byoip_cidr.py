from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateByoipCidr(str, Enum):
    """The state of the address range. advertised: The address range is being advertised to the internet by Amazon Web
    Services. deprovisioned: The address range is deprovisioned. failed-deprovision: The request to deprovision the
    address range was unsuccessful. Ensure that all EIPs from the range have been deallocated and try again.
    failed-provision: The request to provision the address range was unsuccessful. pending-deprovision: You’ve submitted
    a request to deprovision an address range and it's pending. pending-provision: You’ve submitted a request to
    provision an address range and it's pending."""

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


StateByoipCidrOrStr: TypeAlias = Annotated[StateByoipCidr | str, open_enum_validator(StateByoipCidr)]
