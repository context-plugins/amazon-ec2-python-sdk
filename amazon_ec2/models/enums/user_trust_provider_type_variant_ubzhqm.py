from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class UserTrustProviderTypeVariantUbzhqm(str, Enum):
    """The type of user-based trust provider. This parameter is required when the provider type is user."""

    IAM_IDENTITY_CENTER = "iam-identity-center"
    OIDC = "oidc"

    __str__ = str.__str__


UserTrustProviderTypeVariantUbzhqmOrStr: TypeAlias = Annotated[
    UserTrustProviderTypeVariantUbzhqm | str, open_enum_validator(UserTrustProviderTypeVariantUbzhqm)
]
