from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeClientVpnAuthenticationRequest(str, Enum):
    """The type of client authentication to be used."""

    CERTIFICATE_AUTHENTICATION = "certificate-authentication"
    DIRECTORY_SERVICE_AUTHENTICATION = "directory-service-authentication"
    FEDERATED_AUTHENTICATION = "federated-authentication"

    __str__ = str.__str__


TypeClientVpnAuthenticationRequestOrStr: TypeAlias = Annotated[
    TypeClientVpnAuthenticationRequest | str, open_enum_validator(TypeClientVpnAuthenticationRequest)
]
