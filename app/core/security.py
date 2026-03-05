import jwt  # pip install PyJWT[crypto]
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from pydantic import BaseModel
from typing import List

# Auth0 Configuration (Move these to .env later)
AUTH0_DOMAIN = "your-tenant.auth0.com"
AUTH0_AUDIENCE = "https://api.esg-platform.com"
ALGORITHMS = ["RS256"]

security = HTTPBearer()

class UserPayload(BaseModel):
    """The structure of our verified User from the JWT."""
    sub: str        # Auth0 User ID
    email: str
    org_id: str      # Custom claim we will set in Auth0
    role: str        # Custom claim: SUPER_ADMIN, CLIENT_ADMIN, etc.
    permissions: List[str] = []

async def get_current_user(token: HTTPAuthorizationCredentials = Depends(security)) -> UserPayload:
    """
    Decodes and verifies the Auth0 JWT.
    This is used as a dependency in FastAPI routes.
    """
    try:
        # 1. Fetch public keys from Auth0 (In production, cache this!)
        jwks_url = f"https://{AUTH0_DOMAIN}/.well-known/jwks.json"
        jwks_client = jwt.PyJWKClient(jwks_url)
        signing_key = jwks_client.get_signing_key_from_jwt(token.credentials)

        # 2. Decode and Validate
        payload = jwt.decode(
            token.credentials,
            signing_key.key,
            algorithms=ALGORITHMS,
            audience=AUTH0_AUDIENCE,
            issuer=f"https://{AUTH0_DOMAIN}/"
        )
        
        # 3. Map to our Pydantic Model
        # Note: These custom claims must be added via an Auth0 Action/Rule
        return UserPayload(
            sub=payload.get("sub"),
            email=payload.get("https://esg.com/email"),
            org_id=payload.get("https://esg.com/org_id"),
            role=payload.get("https://esg.com/role"),
            permissions=payload.get("permissions", [])
        )

    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=f"Invalid authentication: {str(e)}"
        )