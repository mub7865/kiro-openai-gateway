
import asyncio
import json
import os
from kiro_gateway.auth import KiroAuthManager, AuthType
from kiro_gateway.config import (
    REFRESH_TOKEN, PROFILE_ARN, REGION, KIRO_CREDS_FILE, KIRO_CLI_DB_FILE
)
from kiro_gateway.utils import get_kiro_headers
import httpx

async def check_available_models():
    auth_manager = KiroAuthManager(
        refresh_token=REFRESH_TOKEN,
        profile_arn=PROFILE_ARN,
        region=REGION,
        creds_file=KIRO_CREDS_FILE if KIRO_CREDS_FILE else None,
        sqlite_db=KIRO_CLI_DB_FILE if KIRO_CLI_DB_FILE else None,
    )
    
    print(f"Auth Type: {auth_manager.auth_type}")
    token = await auth_manager.get_access_token()
    headers = get_kiro_headers(auth_manager, token)
    
    params = {"origin": "AI_EDITOR"}
    if auth_manager.auth_type == AuthType.KIRO_DESKTOP and auth_manager.profile_arn:
        params["profileArn"] = auth_manager.profile_arn
        
    print(f"Fetching models from: {auth_manager.q_host}/ListAvailableModels")
    
    async with httpx.AsyncClient(timeout=30) as client:
        response = await client.get(
            f"{auth_manager.q_host}/ListAvailableModels",
            headers=headers,
            params=params
        )
        
        if response.status_code == 200:
            models = response.json().get("models", [])
            print("\nAvailable Models from Kiro API:")
            for m in models:
                print(f"- Name: {m.get('name')}, ID: {m.get('modelId')}")
        else:
            print(f"\nError fetching models: {response.status_code}")
            print(response.text)

if __name__ == "__main__":
    asyncio.run(check_available_models())
