from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ManagedByVpcBlockPublicAccessOptions(str, Enum):
    """The entity that manages the state of VPC BPA. Possible values include: account - The state is managed by the
    account. declarative-policy - The state is managed by a declarative policy and can't be modified by the account."""

    ACCOUNT = "account"
    DECLARATIVE_POLICY = "declarative-policy"

    __str__ = str.__str__


ManagedByVpcBlockPublicAccessOptionsOrStr: TypeAlias = Annotated[
    ManagedByVpcBlockPublicAccessOptions | str, open_enum_validator(ManagedByVpcBlockPublicAccessOptions)
]
