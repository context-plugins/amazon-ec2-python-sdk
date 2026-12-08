from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class HttpTokensInstanceMetadataOptionsRequest(str, Enum):
    """Indicates whether IMDSv2 is required. optional - IMDSv2 is optional, which means that you can use either IMDSv2
    or IMDSv1. required - IMDSv2 is required, which means that IMDSv1 is disabled, and you must use IMDSv2. Default: If
    the value of ImdsSupport for the Amazon Machine Image (AMI) for your instance is v2.0 and the account level default
    is set to no-preference, the default is required. If the value of ImdsSupport for the Amazon Machine Image (AMI) for
    your instance is v2.0, but the account level default is set to V1 or V2, the default is optional. The default value
    can also be affected by"""

    OPTIONAL = "optional"
    REQUIRED = "required"

    __str__ = str.__str__


HttpTokensInstanceMetadataOptionsRequestOrStr: TypeAlias = Annotated[
    HttpTokensInstanceMetadataOptionsRequest | str, open_enum_validator(HttpTokensInstanceMetadataOptionsRequest)
]
