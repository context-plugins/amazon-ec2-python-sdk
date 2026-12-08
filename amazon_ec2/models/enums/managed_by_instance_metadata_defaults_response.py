from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ManagedByInstanceMetadataDefaultsResponse(str, Enum):
    """The entity that manages the IMDS default settings. Possible values include: account - The IMDS default settings
    are managed by the account. declarative-policy - The IMDS default settings are managed by a declarative policy and
    can't be modified by the account."""

    ACCOUNT = "account"
    DECLARATIVE_POLICY = "declarative-policy"

    __str__ = str.__str__


ManagedByInstanceMetadataDefaultsResponseOrStr: TypeAlias = Annotated[
    ManagedByInstanceMetadataDefaultsResponse | str, open_enum_validator(ManagedByInstanceMetadataDefaultsResponse)
]
