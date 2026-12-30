
# EduPulse JWT Authentication Flow

## 1. Login and Token Generation

```mermaid
flowchart TD
    A[User submits email and password] --> B[FastAPI Login Endpoint]
    B --> C[Find user in PostgreSQL]
    C --> D{User exists and active?}
    D -->|No| E[Return 401 Unauthorized]
    D -->|Yes| F[Verify password using Argon2]
    F --> G{Password valid?}
    G -->|No| E
    G -->|Yes| H[Generate JWT Access Token]
    H --> I[Return Bearer Token]
```

## 2. Protected API Access

```mermaid
flowchart TD
    A[Client sends API request] --> B[HTTP Bearer extracts token]
    B --> C[Decode and validate JWT]
    C --> D{Token valid?}
    D -->|No| E[Return 401 Unauthorized]
    D -->|Yes| F[Extract User ID from JWT]
    F --> G[Fetch user from PostgreSQL]
    G --> H{User exists and active?}
    H -->|No| E
    H -->|Yes| I[Allow authenticated access]
    I --> J[Execute protected endpoint]
    J --> K[Return API response]
```

## 3. Role-Based Authorization

```mermaid
flowchart TD
    A[Authenticated User] --> B[Role Authorization Check]
    B --> C{Role permitted?}
    C -->|Yes| D[Allow operation]
    C -->|No| E[Return 403 Forbidden]
```

## Flow Summary

1. Credentials are verified during login.
2. A JWT access token is generated after successful authentication.
3. The client sends the token with protected API requests.
4. FastAPI validates the token and retrieves the user.
5. Role-based dependencies restrict access to permitted operations.
