from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ImdsSupport(str, Enum):
    """If v2.0, it indicates that IMDSv2 is specified in the AMI. Instances launched from this AMI will have HttpTokens
    automatically set to required so that, by default, the instance requires that IMDSv2 is used when requesting
    instance metadata. In addition, HttpPutResponseHopLimit is set to 2. For more information, see Configure the AMI in
    the Amazon EC2 User Guide."""

    V2_0 = "v2.0"

    __str__ = str.__str__


ImdsSupportOrStr: TypeAlias = Annotated[ImdsSupport | str, open_enum_validator(ImdsSupport)]
