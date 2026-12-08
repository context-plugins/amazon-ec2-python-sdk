from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeVerifiedAccessInstanceUserTrustProviderClientConfiguration(str, Enum):
    """The trust provider type."""

    IAM_IDENTITY_CENTER = "iam-identity-center"
    OIDC = "oidc"

    __str__ = str.__str__


TypeVerifiedAccessInstanceUserTrustProviderClientConfigurationOrStr: TypeAlias = Annotated[
    TypeVerifiedAccessInstanceUserTrustProviderClientConfiguration | str,
    open_enum_validator(TypeVerifiedAccessInstanceUserTrustProviderClientConfiguration),
]
