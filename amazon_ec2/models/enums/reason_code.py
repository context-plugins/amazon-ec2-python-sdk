from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ReasonCode(str, Enum):
    INSTANCE_STUCK_IN_STATE = "instance-stuck-in-state"
    UNRESPONSIVE = "unresponsive"
    NOT_ACCEPTING_CREDENTIALS = "not-accepting-credentials"
    PASSWORD_NOT_AVAILABLE = "password-not-available"
    PERFORMANCE_NETWORK = "performance-network"
    PERFORMANCE_INSTANCE_STORE = "performance-instance-store"
    PERFORMANCE_EBS_VOLUME = "performance-ebs-volume"
    PERFORMANCE_OTHER = "performance-other"
    OTHER = "other"

    __str__ = str.__str__


ReasonCodeOrStr: TypeAlias = Annotated[ReasonCode | str, open_enum_validator(ReasonCode)]
