import re
import json

text = "Net Payable: ₹ 1,25,500.50"
pattern = r"(Net\s*Payable[:\-]?\s*)(₹|Rs\\.?)?\s?([\d,]+\.?\d*)"

match = re.search(pattern, text, re.IGNORECASE)
if match:
    print("Match found!")
    print(match.groups())
else:
    print("No match.")

# Check loaded from json
with open("config/patterns.json", "r") as f:
    patterns = json.load(f)
    json_pattern = patterns["total_amount"][1]
    print(f"JSON Pattern: {json_pattern}")
    match_json = re.search(json_pattern, text, re.IGNORECASE)
    if match_json:
        print("JSON Match found!")
        print(match_json.groups())
    else:
        print("No JSON match.")
