from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class UserTrustProviderType(str, Enum):
    """The type of user-based trust provider."""

    IAM_IDENTITY_CENTER = "iam-identity-center"
    OIDC = "oidc"

    __str__ = str.__str__


UserTrustProviderTypeOrStr: TypeAlias = Annotated[
    UserTrustProviderType | str, open_enum_validator(UserTrustProviderType)
]
