from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class HostnameTypeAmazonElasticComputeCloudLaunchTemplateVersionApi(str, Enum):
    """The type of hostname for Amazon EC2 instances. For IPv4 only subnets, an instance DNS name must be based on the
    instance IPv4 address. For IPv6 native subnets, an instance DNS name must be based on the instance ID. For
    dual-stack subnets, you can specify whether DNS names use the instance IPv4 address or the instance ID."""

    IP_NAME = "ip-name"
    RESOURCE_NAME = "resource-name"

    __str__ = str.__str__


HostnameTypeAmazonElasticComputeCloudLaunchTemplateVersionApiOrStr: TypeAlias = Annotated[
    HostnameTypeAmazonElasticComputeCloudLaunchTemplateVersionApi | str,
    open_enum_validator(HostnameTypeAmazonElasticComputeCloudLaunchTemplateVersionApi),
]
