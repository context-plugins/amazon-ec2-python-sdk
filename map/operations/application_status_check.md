<!-- Generated file — do not edit; regenerated with the SDK. -->

# ApplicationStatusCheck — operations

Accessor: `client.application_status_check` · Source: `amazon_ec2/apis/application_status_check.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.application_status_check.associate_application_status_check

- **Route**: `POST /?Action=AssociateApplicationStatusCheck`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def associate_application_status_check(body: ActionAssociateApplicationStatusCheckRequest | ActionAssociateApplicationStatusCheckRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionAssociateApplicationStatusCheckRequest` | `amazon_ec2/models/action_associate_application_status_check_request.py` |
| `ActionAssociateApplicationStatusCheckRequestDict` | `amazon_ec2/models/action_associate_application_status_check_request.py` |

### client.application_status_check.create_application_status_check

- **Route**: `POST /?Action=CreateApplicationStatusCheck`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_application_status_check(body: ActionCreateApplicationStatusCheckRequest | ActionCreateApplicationStatusCheckRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateApplicationStatusCheckRequest` | `amazon_ec2/models/action_create_application_status_check_request.py` |
| `ActionCreateApplicationStatusCheckRequestDict` | `amazon_ec2/models/action_create_application_status_check_request.py` |

### client.application_status_check.delete_application_status_check

- **Route**: `POST /?Action=DeleteApplicationStatusCheck`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_application_status_check(body: ActionDeleteApplicationStatusCheckRequest | ActionDeleteApplicationStatusCheckRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeleteApplicationStatusCheckRequest` | `amazon_ec2/models/action_delete_application_status_check_request.py` |
| `ActionDeleteApplicationStatusCheckRequestDict` | `amazon_ec2/models/action_delete_application_status_check_request.py` |

### client.application_status_check.describe_application_status_checks

- **Route**: `POST /?Action=DescribeApplicationStatusChecks`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_application_status_checks(body: ActionDescribeApplicationStatusChecksRequest | ActionDescribeApplicationStatusChecksRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeApplicationStatusChecksRequest` | `amazon_ec2/models/action_describe_application_status_checks_request.py` |
| `ActionDescribeApplicationStatusChecksRequestDict` | `amazon_ec2/models/action_describe_application_status_checks_request.py` |

### client.application_status_check.disassociate_application_status_check

- **Route**: `POST /?Action=DisassociateApplicationStatusCheck`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def disassociate_application_status_check(body: ActionDisassociateApplicationStatusCheckRequest | ActionDisassociateApplicationStatusCheckRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDisassociateApplicationStatusCheckRequest` | `amazon_ec2/models/action_disassociate_application_status_check_request.py` |
| `ActionDisassociateApplicationStatusCheckRequestDict` | `amazon_ec2/models/action_disassociate_application_status_check_request.py` |

### client.application_status_check.modify_application_status_check

- **Route**: `POST /?Action=ModifyApplicationStatusCheck`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def modify_application_status_check(body: ActionModifyApplicationStatusCheckRequest | ActionModifyApplicationStatusCheckRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionModifyApplicationStatusCheckRequest` | `amazon_ec2/models/action_modify_application_status_check_request.py` |
| `ActionModifyApplicationStatusCheckRequestDict` | `amazon_ec2/models/action_modify_application_status_check_request.py` |

