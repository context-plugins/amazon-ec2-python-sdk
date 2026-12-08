from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CodeAmazonElasticComputeCloudVpcPeeringConnectionApi(str, Enum):
    """The status of the VPC peering connection."""

    INITIATING_REQUEST = "initiating-request"
    PENDING_ACCEPTANCE = "pending-acceptance"
    ACTIVE = "active"
    DELETED = "deleted"
    REJECTED = "rejected"
    FAILED = "failed"
    EXPIRED = "expired"
    PROVISIONING = "provisioning"
    DELETING = "deleting"

    __str__ = str.__str__


CodeAmazonElasticComputeCloudVpcPeeringConnectionApiOrStr: TypeAlias = Annotated[
    CodeAmazonElasticComputeCloudVpcPeeringConnectionApi | str,
    open_enum_validator(CodeAmazonElasticComputeCloudVpcPeeringConnectionApi),
]
