from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PrincipalType(str, Enum):
    """The type of principal."""

    ALL = "All"
    SERVICE = "Service"
    ORGANIZATION_UNIT = "OrganizationUnit"
    ACCOUNT = "Account"
    USER = "User"
    ROLE = "Role"

    __str__ = str.__str__


PrincipalTypeOrStr: TypeAlias = Annotated[PrincipalType | str, open_enum_validator(PrincipalType)]
