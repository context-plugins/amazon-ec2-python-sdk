<!-- Generated file — do not edit; regenerated with the SDK. -->

# Keypairs — operations

Accessor: `client.keypairs` · Source: `amazon_ec2/apis/keypairs.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.keypairs.create_key_pair

- **Route**: `POST /?Action=CreateKeyPair`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_key_pair(body: ActionCreateKeyPairRequest | ActionCreateKeyPairRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateKeyPairRequest` | `amazon_ec2/models/action_create_key_pair_request.py` |
| `ActionCreateKeyPairRequestDict` | `amazon_ec2/models/action_create_key_pair_request.py` |

### client.keypairs.delete_key_pair

- **Route**: `POST /?Action=DeleteKeyPair`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_key_pair(body: ActionDeleteKeyPairRequest | ActionDeleteKeyPairRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeleteKeyPairRequest` | `amazon_ec2/models/action_delete_key_pair_request.py` |
| `ActionDeleteKeyPairRequestDict` | `amazon_ec2/models/action_delete_key_pair_request.py` |

### client.keypairs.describe_key_pairs

- **Route**: `POST /?Action=DescribeKeyPairs`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_key_pairs(body: ActionDescribeKeyPairsRequest | ActionDescribeKeyPairsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeKeyPairsRequest` | `amazon_ec2/models/action_describe_key_pairs_request.py` |
| `ActionDescribeKeyPairsRequestDict` | `amazon_ec2/models/action_describe_key_pairs_request.py` |

### client.keypairs.import_key_pair

- **Route**: `POST /?Action=ImportKeyPair`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def import_key_pair(body: ActionImportKeyPairRequest | ActionImportKeyPairRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionImportKeyPairRequest` | `amazon_ec2/models/action_import_key_pair_request.py` |
| `ActionImportKeyPairRequestDict` | `amazon_ec2/models/action_import_key_pair_request.py` |

