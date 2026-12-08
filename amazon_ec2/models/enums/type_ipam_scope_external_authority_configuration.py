from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeIpamScopeExternalAuthorityConfiguration(str, Enum):
    """The type of external authority managing this scope. Currently supports Infoblox for integration with Infoblox
    Universal DDI."""

    INFOBLOX = "infoblox"

    __str__ = str.__str__


TypeIpamScopeExternalAuthorityConfigurationOrStr: TypeAlias = Annotated[
    TypeIpamScopeExternalAuthorityConfiguration | str, open_enum_validator(TypeIpamScopeExternalAuthorityConfiguration)
]
