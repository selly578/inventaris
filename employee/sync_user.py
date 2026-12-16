from django.conf import settings
import msal 
import requests


class SyncEmployee:
    def __init__(self):
        app = msal.ConfidentialClientApplication(
            settings.CLIENT_ID,
            authority=f"https://login.microsoftonline.com/{settings.TENANT_ID}",
            client_credential=settings.CLIENT_SECRET
        )

        result = app.acquire_token_for_client(
            scopes=["https://graph.microsoft.com/.default"]
        )
        self.result = result

    def sync(self):
        url = "https://graph.microsoft.com/v1.0/users"

        params = {
            "$select": (
                "displayName,mail,userPrincipalName,"
                "accountEnabled,jobTitle,department,createdDateTime,accountEnabled"
            ),    
            "$filter": "accountEnabled eq true and endsWith(userPrincipalName, '@amanibank.id') and userType eq 'Member'",
            
        }

        headers = {
            "Authorization": f"Bearer {self.result['access_token']}"
        }

        response = requests.get(
            url,
            headers=headers,
            params=params,
            timeout=30
        )

        return response
    
    