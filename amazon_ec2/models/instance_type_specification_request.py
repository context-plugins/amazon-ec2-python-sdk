from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InstanceTypeSpecificationRequest(SdkBaseModel):
    supported_instance_types: Optional[list[str]] = Field(default=UNSET, alias="SupportedInstanceTypes")
    """The instance types that the AMI supports. You can specify instance type names or use wildcard patterns (for
    example, t3.*). Constraints: Maximum 100 entries. Each entry must be 1-24 characters and match the pattern
    ^[A-Za-z0-9_.*-]+$. Consecutive wildcard characters (**) are not allowed. Entries must be unique within each list
    and across both lists; duplicate entries cause the request to fail."""

    unsupported_instance_types: Optional[list[str]] = Field(default=UNSET, alias="UnsupportedInstanceTypes")
    """The instance types that the AMI does not support. You can specify instance type names or use wildcard patterns
    (for example, t3.*). Constraints: Maximum 100 entries. Each entry must be 1-24 characters and match the pattern
    ^[A-Za-z0-9_.*-]+$. Consecutive wildcard characters (**) are not allowed. Entries must be unique within each list
    and across both lists; duplicate entries cause the request to fail."""


class InstanceTypeSpecificationRequestDict(TypedDict):
    supported_instance_types: NotRequired[list[str]]
    unsupported_instance_types: NotRequired[list[str]]
