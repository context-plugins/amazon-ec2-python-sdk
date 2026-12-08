from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ResourceTypeIpamPolicyDocument(str, Enum):
    """The resource type of the IPAM policy document. The Amazon Web Services service or resource type that can use IP
    addresses through IPAM policies. Supported services and resource types include: Elastic IP addresses"""

    ALB = "alb"
    EIP = "eip"
    RDS = "rds"
    RNAT = "rnat"

    __str__ = str.__str__


ResourceTypeIpamPolicyDocumentOrStr: TypeAlias = Annotated[
    ResourceTypeIpamPolicyDocument | str, open_enum_validator(ResourceTypeIpamPolicyDocument)
]
