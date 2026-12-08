<!-- Generated file — do not edit; regenerated with the SDK. -->

# VerifiedAccessTrustProviderApi — operations

Accessor: `client.verified_access_trust_provider_api` · Source: `amazon_ec2/apis/verified_access_trust_provider_api.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.verified_access_trust_provider_api.attach_verified_access_trust_provider

- **Route**: `POST /?Action=AttachVerifiedAccessTrustProvider`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def attach_verified_access_trust_provider(body: ActionAttachVerifiedAccessTrustProviderRequest | ActionAttachVerifiedAccessTrustProviderRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionAttachVerifiedAccessTrustProviderRequest` | `amazon_ec2/models/action_attach_verified_access_trust_provider_request.py` |
| `ActionAttachVerifiedAccessTrustProviderRequestDict` | `amazon_ec2/models/action_attach_verified_access_trust_provider_request.py` |

### client.verified_access_trust_provider_api.create_verified_access_trust_provider

- **Route**: `POST /?Action=CreateVerifiedAccessTrustProvider`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_verified_access_trust_provider(body: ActionCreateVerifiedAccessTrustProviderRequest | ActionCreateVerifiedAccessTrustProviderRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateVerifiedAccessTrustProviderRequest` | `amazon_ec2/models/action_create_verified_access_trust_provider_request.py` |
| `ActionCreateVerifiedAccessTrustProviderRequestDict` | `amazon_ec2/models/action_create_verified_access_trust_provider_request.py` |

### client.verified_access_trust_provider_api.delete_verified_access_trust_provider

- **Route**: `POST /?Action=DeleteVerifiedAccessTrustProvider`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_verified_access_trust_provider(body: ActionDeleteVerifiedAccessTrustProviderRequest | ActionDeleteVerifiedAccessTrustProviderRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeleteVerifiedAccessTrustProviderRequest` | `amazon_ec2/models/action_delete_verified_access_trust_provider_request.py` |
| `ActionDeleteVerifiedAccessTrustProviderRequestDict` | `amazon_ec2/models/action_delete_verified_access_trust_provider_request.py` |

### client.verified_access_trust_provider_api.describe_verified_access_trust_providers

- **Route**: `POST /?Action=DescribeVerifiedAccessTrustProviders`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_verified_access_trust_providers(body: ActionDescribeVerifiedAccessTrustProvidersRequest | ActionDescribeVerifiedAccessTrustProvidersRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeVerifiedAccessTrustProvidersRequest` | `amazon_ec2/models/action_describe_verified_access_trust_providers_request.py` |
| `ActionDescribeVerifiedAccessTrustProvidersRequestDict` | `amazon_ec2/models/action_describe_verified_access_trust_providers_request.py` |

### client.verified_access_trust_provider_api.detach_verified_access_trust_provider

- **Route**: `POST /?Action=DetachVerifiedAccessTrustProvider`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def detach_verified_access_trust_provider(body: ActionDetachVerifiedAccessTrustProviderRequest | ActionDetachVerifiedAccessTrustProviderRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDetachVerifiedAccessTrustProviderRequest` | `amazon_ec2/models/action_detach_verified_access_trust_provider_request.py` |
| `ActionDetachVerifiedAccessTrustProviderRequestDict` | `amazon_ec2/models/action_detach_verified_access_trust_provider_request.py` |

### client.verified_access_trust_provider_api.modify_verified_access_trust_provider

- **Route**: `POST /?Action=ModifyVerifiedAccessTrustProvider`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def modify_verified_access_trust_provider(body: ActionModifyVerifiedAccessTrustProviderRequest | ActionModifyVerifiedAccessTrustProviderRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionModifyVerifiedAccessTrustProviderRequest` | `amazon_ec2/models/action_modify_verified_access_trust_provider_request.py` |
| `ActionModifyVerifiedAccessTrustProviderRequestDict` | `amazon_ec2/models/action_modify_verified_access_trust_provider_request.py` |

