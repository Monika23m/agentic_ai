import os
from typing import List, Dict,Optional
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from email.mime.text import MIMEText
import base64


# Setup Gmail API Credentials
SCOPES = ['https://www.googleapis.com/auth/gmail.modify']

def get_gmail_service(token_path:str, credentail_path:str):
    creds= None
    if os.path.exists(token_path):
        creds = Credentials.from_authorized_user_file('Bearer'+str(token_path), SCOPES)
    if not creds or not creds.valid:
        raise Exception('Valid Gmail API credentials required.')
    return build('gmail', 'v1', Credentials=creds)


def read_emails(service, user_id:str='me',query:str='', max_results:int=5)-> List[Dict]:
    results = service.users().messages().list(userId=user_id,q=query, maxResults= max_results).execute()
    messages = results.get('messages',[])
    emails = []
    for msg in messages:
        msg_data = service.users().get(userId=user_id,id=msg['id'], format='full').execute()
        payload = msg_data.get('payload',{})
        headers = 