from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class KeyFormatAmazonElasticComputeCloudOperationsApi(str, Enum):
    """The required public endorsement key format. Specify der for a DER-encoded public key that is compatible with
    OpenSSL. Specify tpmt for a TPM 2.0 format that is compatible with tpm2-tools. The returned key is base64
    encoded."""

    DER = "der"
    TPMT = "tpmt"

    __str__ = str.__str__


KeyFormatAmazonElasticComputeCloudOperationsApiOrStr: TypeAlias = Annotated[
    KeyFormatAmazonElasticComputeCloudOperationsApi | str,
    open_enum_validator(KeyFormatAmazonElasticComputeCloudOperationsApi),
]
