import argparse
from datetime import datetime
import sys
import os

parser = argparse.ArgumentParser(description="Clima scriptador")
parser.add_argument("-user", type=str, help="username to send the message", default="default")
args = parser.parse_args()

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../montage')))
from montage import MontageText

with open("/sys/class/thermal/thermal_zone0/temp") as f:
	temperature_motherboard = (f"{int(f.read().strip()) / 1000} °C")
	
with open("/sys/class/thermal/thermal_zone1/temp") as f:
	temperature_cpu = (f"{int(f.read().strip()) / 1000} °C")
	
hostname = os.uname().nodename

output = (
	f"🐧 <b>Host:</b> {hostname} \n"
	f"🗓️ <b>Date:</b> {datetime.now().strftime('%d/%m/%Y %H:%M')}\n\n"
	"🌡️ <b>Temperature:</b> \n\n"
	f"<b>Motherboard:</b> {temperature_motherboard}\n"
	f"<b>CPU:</b> {temperature_cpu}"
)

montage = MontageText(output, args.user)
montage.execute()