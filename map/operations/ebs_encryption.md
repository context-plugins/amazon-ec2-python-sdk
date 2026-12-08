<!-- Generated file — do not edit; regenerated with the SDK. -->

# EbsEncryption — operations

Accessor: `client.ebs_encryption` · Source: `amazon_ec2/apis/ebs_encryption.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.ebs_encryption.disable_ebs_encryption_by_default

- **Route**: `POST /?Action=DisableEbsEncryptionByDefault`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def disable_ebs_encryption_by_default(body: ActionDisableEbsEncryptionByDefaultRequest | ActionDisableEbsEncryptionByDefaultRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDisableEbsEncryptionByDefaultRequest` | `amazon_ec2/models/action_disable_ebs_encryption_by_default_request.py` |
| `ActionDisableEbsEncryptionByDefaultRequestDict` | `amazon_ec2/models/action_disable_ebs_encryption_by_default_request.py` |

### client.ebs_encryption.enable_ebs_encryption_by_default

- **Route**: `POST /?Action=EnableEbsEncryptionByDefault`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def enable_ebs_encryption_by_default(body: ActionEnableEbsEncryptionByDefaultRequest | ActionEnableEbsEncryptionByDefaultRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionEnableEbsEncryptionByDefaultRequest` | `amazon_ec2/models/action_enable_ebs_encryption_by_default_request.py` |
| `ActionEnableEbsEncryptionByDefaultRequestDict` | `amazon_ec2/models/action_enable_ebs_encryption_by_default_request.py` |

### client.ebs_encryption.get_ebs_encryption_by_default

- **Route**: `POST /?Action=GetEbsEncryptionByDefault`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_ebs_encryption_by_default(body: ActionGetEbsEncryptionByDefaultRequest | ActionGetEbsEncryptionByDefaultRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionGetEbsEncryptionByDefaultRequest` | `amazon_ec2/models/action_get_ebs_encryption_by_default_request.py` |
| `ActionGetEbsEncryptionByDefaultRequestDict` | `amazon_ec2/models/action_get_ebs_encryption_by_default_request.py` |

