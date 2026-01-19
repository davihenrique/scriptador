
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../services')))
from restfull_client import RestfullClient


def get_chat_id(user):
    config_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '../config/users.json'))
    import json
    with open(config_path, 'r') as f:
        users = json.load(f)
    for u in users:
        if u['username'] == user:
            return u['chat_id']
    return None

def get_token():
    config_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '../config/config.json'))
    import json
    with open(config_path, 'r') as f:
        config = json.load(f)
    return config['token']

class MontageText:
    def __init__(self, text, user):
        self.text = text
        self.user = user

    def execute(self):
        chat_id = get_chat_id(self.user)
        token = get_token()
        RestfullClient.post(self.text, chat_id, token)
