from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ReturnCode(str, Enum):
    """The result code from the snapshot deletion attempt. Possible values: success - The snapshot was successfully
    deleted. skipped - The snapshot was not deleted because it's associated with other AMIs. missing-permissions - The
    snapshot was not deleted because the role lacks DeleteSnapshot permissions. For more information, see How Amazon EBS
    works with IAM. internal-error - The snapshot was not deleted due to a server error. client-error - The snapshot was
    not deleted due to a client configuration error. For details about an error, check the DeleteSnapshot event in the
    CloudTrail event history. F"""

    SUCCESS = "success"
    SKIPPED = "skipped"
    MISSING_PERMISSIONS = "missing-permissions"
    INTERNAL_ERROR = "internal-error"
    CLIENT_ERROR = "client-error"

    __str__ = str.__str__


ReturnCodeOrStr: TypeAlias = Annotated[ReturnCode | str, open_enum_validator(ReturnCode)]
