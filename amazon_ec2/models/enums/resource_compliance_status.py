from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ResourceComplianceStatus(str, Enum):
    """The compliance status of a resource. For more information on compliance statuses, see Monitor CIDR usage by
    resource in the Amazon VPC IPAM User Guide."""

    COMPLIANT = "compliant"
    NONCOMPLIANT = "noncompliant"
    UNMANAGED = "unmanaged"
    IGNORED = "ignored"

    __str__ = str.__str__


ResourceComplianceStatusOrStr: TypeAlias = Annotated[
    ResourceComplianceStatus | str, open_enum_validator(ResourceComplianceStatus)
]
