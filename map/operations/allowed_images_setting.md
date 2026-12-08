<!-- Generated file — do not edit; regenerated with the SDK. -->

# AllowedImagesSetting — operations

Accessor: `client.allowed_images_setting` · Source: `amazon_ec2/apis/allowed_images_setting.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.allowed_images_setting.disable_allowed_images_settings

- **Route**: `POST /?Action=DisableAllowedImagesSettings`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def disable_allowed_images_settings(body: ActionDisableAllowedImagesSettingsRequest | ActionDisableAllowedImagesSettingsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDisableAllowedImagesSettingsRequest` | `amazon_ec2/models/action_disable_allowed_images_settings_request.py` |
| `ActionDisableAllowedImagesSettingsRequestDict` | `amazon_ec2/models/action_disable_allowed_images_settings_request.py` |

### client.allowed_images_setting.enable_allowed_images_settings

- **Route**: `POST /?Action=EnableAllowedImagesSettings`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def enable_allowed_images_settings(body: ActionEnableAllowedImagesSettingsRequest | ActionEnableAllowedImagesSettingsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionEnableAllowedImagesSettingsRequest` | `amazon_ec2/models/action_enable_allowed_images_settings_request.py` |
| `ActionEnableAllowedImagesSettingsRequestDict` | `amazon_ec2/models/action_enable_allowed_images_settings_request.py` |

### client.allowed_images_setting.get_allowed_images_settings

- **Route**: `POST /?Action=GetAllowedImagesSettings`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_allowed_images_settings(body: ActionGetAllowedImagesSettingsRequest | ActionGetAllowedImagesSettingsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionGetAllowedImagesSettingsRequest` | `amazon_ec2/models/action_get_allowed_images_settings_request.py` |
| `ActionGetAllowedImagesSettingsRequestDict` | `amazon_ec2/models/action_get_allowed_images_settings_request.py` |

