from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ManagedBy(str, Enum):
    """The entity that manages the Allowed AMIs settings. Possible values include: account - The Allowed AMIs settings
    is managed by the account. declarative-policy - The Allowed AMIs settings is managed by a declarative policy and
    can't be modified by the account."""

    ACCOUNT = "account"
    DECLARATIVE_POLICY = "declarative-policy"

    __str__ = str.__str__


ManagedByOrStr: TypeAlias = Annotated[ManagedBy | str, open_enum_validator(ManagedBy)]
