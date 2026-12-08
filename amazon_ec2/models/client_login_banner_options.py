from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ClientLoginBannerOptions(SdkBaseModel):
    enabled: Optional[bool] = Field(default=UNSET, alias="Enabled")
    """Enable or disable a customizable text banner that will be displayed on Amazon Web Services provided clients when
    a VPN session is established. Valid values: true | false Default value: false"""

    banner_text: Optional[str] = Field(default=UNSET, alias="BannerText")
    """Customizable text that will be displayed in a banner on Amazon Web Services provided clients when a VPN session
    is established. UTF-8 encoded characters only. Maximum of 1400 characters."""


class ClientLoginBannerOptionsDict(TypedDict):
    enabled: NotRequired[bool]
    banner_text: NotRequired[str]
