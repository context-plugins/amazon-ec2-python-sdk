from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PreviousFleetStateAmazonElasticComputeCloudFleetApi(str, Enum):
    """The previous state of the EC2 Fleet."""

    SUBMITTED = "submitted"
    ACTIVE = "active"
    DELETED = "deleted"
    FAILED = "failed"
    DELETED_RUNNING = "deleted_running"
    DELETED_TERMINATING = "deleted_terminating"
    MODIFYING = "modifying"

    __str__ = str.__str__


PreviousFleetStateAmazonElasticComputeCloudFleetApiOrStr: TypeAlias = Annotated[
    PreviousFleetStateAmazonElasticComputeCloudFleetApi | str,
    open_enum_validator(PreviousFleetStateAmazonElasticComputeCloudFleetApi),
]
