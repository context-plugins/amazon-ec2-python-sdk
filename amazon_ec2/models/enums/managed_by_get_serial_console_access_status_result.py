from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ManagedByGetSerialConsoleAccessStatusResult(str, Enum):
    """The entity that manages access to the serial console. Possible values include: account - Access is managed by the
    account. declarative-policy - Access is managed by a declarative policy and can't be modified by the account."""

    ACCOUNT = "account"
    DECLARATIVE_POLICY = "declarative-policy"

    __str__ = str.__str__


ManagedByGetSerialConsoleAccessStatusResultOrStr: TypeAlias = Annotated[
    ManagedByGetSerialConsoleAccessStatusResult | str, open_enum_validator(ManagedByGetSerialConsoleAccessStatusResult)
]
