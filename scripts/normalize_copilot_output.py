import json
import re
import sys


def normalize(raw):
    text = raw.strip()
    try:
        payload = json.loads(text)
        if isinstance(payload, list):
            return payload
        if isinstance(payload, dict):
            return payload.get("findings", [])
    except json.JSONDecodeError:
        pass

    match = re.search(r"```(?:json)?\s*(\[.*?\])\s*```", text, re.DOTALL)
    if match:
        try:
            return json.loads(match.group(1))
        except json.JSONDecodeError:
            return []
    return []


def main():
    source, destination = sys.argv[1], sys.argv[2]
    with open(source, "r", encoding="utf-8") as handle:
        findings = normalize(handle.read())
    with open(destination, "w", encoding="utf-8") as handle:
        json.dump(findings, handle)


if __name__ == "__main__":
    main()
