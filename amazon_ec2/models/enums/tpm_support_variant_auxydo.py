from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TpmSupportVariantAuxydo(str, Enum):
    """Set to v2.0 to enable Trusted Platform Module (TPM) support. For more information, see NitroTPM in the Amazon EC2
    User Guide."""

    V2_0 = "v2.0"

    __str__ = str.__str__


TpmSupportVariantAuxydoOrStr: TypeAlias = Annotated[
    TpmSupportVariantAuxydo | str, open_enum_validator(TpmSupportVariantAuxydo)
]
