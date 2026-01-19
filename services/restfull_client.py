
import requests

class RestfullClient:
	@staticmethod
	def post(msg, chat_id, token, parse_mode="HTML"):
		url = f"https://api.telegram.org/bot{token}/sendMessage"
		data = {
			"chat_id": chat_id,
			"parse_mode": parse_mode,
			"text": msg
		}
		response = requests.post(url, data=data)
		return response


