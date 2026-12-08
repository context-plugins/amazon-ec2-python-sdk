from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CodeClientCertificateRevocationListStatus(str, Enum):
    """The state of the client certificate revocation list."""

    PENDING = "pending"
    ACTIVE = "active"

    __str__ = str.__str__


CodeClientCertificateRevocationListStatusOrStr: TypeAlias = Annotated[
    CodeClientCertificateRevocationListStatus | str, open_enum_validator(CodeClientCertificateRevocationListStatus)
]
