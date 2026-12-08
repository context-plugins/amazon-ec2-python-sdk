from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.apple_internal import AppleInternalOrStr
from .enums.base_system import BaseSystemOrStr
from .enums.d_trace_restrictions import DTraceRestrictionsOrStr
from .enums.debugging_restrictions import DebuggingRestrictionsOrStr
from .enums.filesystem_protections import FilesystemProtectionsOrStr
from .enums.kext_signing import KextSigningOrStr
from .enums.nvram_protections import NvramProtectionsOrStr
from .enums.status_mac_system_integrity_protection_configuration import (
    StatusMacSystemIntegrityProtectionConfigurationOrStr,
)


class MacSystemIntegrityProtectionConfiguration(SdkBaseModel):
    apple_internal: Optional[AppleInternalOrStr] = Field(default=UNSET, alias="AppleInternal")
    """Indicates whether Apple Internal was enabled or disabled by the task."""

    base_system: Optional[BaseSystemOrStr] = Field(default=UNSET, alias="BaseSystem")
    """Indicates whether Base System was enabled or disabled by the task."""

    debugging_restrictions: Optional[DebuggingRestrictionsOrStr] = Field(default=UNSET, alias="DebuggingRestrictions")
    """Indicates whether Debugging Restrictions was enabled or disabled by the task."""

    d_trace_restrictions: Optional[DTraceRestrictionsOrStr] = Field(default=UNSET, alias="DTraceRestrictions")
    """Indicates whether Dtrace Restrictions was enabled or disabled by the task."""

    filesystem_protections: Optional[FilesystemProtectionsOrStr] = Field(default=UNSET, alias="FilesystemProtections")
    """Indicates whether Filesystem Protections was enabled or disabled by the task."""

    kext_signing: Optional[KextSigningOrStr] = Field(default=UNSET, alias="KextSigning")
    """Indicates whether Kext Signing was enabled or disabled by the task."""

    nvram_protections: Optional[NvramProtectionsOrStr] = Field(default=UNSET, alias="NvramProtections")
    """Indicates whether NVRAM Protections was enabled or disabled by the task."""

    status: Optional[StatusMacSystemIntegrityProtectionConfigurationOrStr] = Field(default=UNSET, alias="Status")
    """Indicates SIP was enabled or disabled by the task."""


class MacSystemIntegrityProtectionConfigurationDict(TypedDict):
    apple_internal: NotRequired[AppleInternalOrStr]
    base_system: NotRequired[BaseSystemOrStr]
    debugging_restrictions: NotRequired[DebuggingRestrictionsOrStr]
    d_trace_restrictions: NotRequired[DTraceRestrictionsOrStr]
    filesystem_protections: NotRequired[FilesystemProtectionsOrStr]
    kext_signing: NotRequired[KextSigningOrStr]
    nvram_protections: NotRequired[NvramProtectionsOrStr]
    status: NotRequired[StatusMacSystemIntegrityProtectionConfigurationOrStr]
