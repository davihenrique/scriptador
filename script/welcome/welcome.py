import argparse
import os
import sys

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../montage')))
from montage import MontageText

parser = argparse.ArgumentParser(description="Welcome")
parser.add_argument("-user", type=str, help="username to send the message", default="default")
args = parser.parse_args()

hostname = os.uname().nodename

output = (
	f"🐧 {hostname} \n"
    "<b>ON</b> ✅"
)

montage = MontageText(output, args.user)
montage.execute()
