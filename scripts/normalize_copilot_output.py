import json
import re
import sys


def finding_list(value):
    if isinstance(value, list):
        findings = [
            item for item in value
            if isinstance(item, dict)
            and all(key in item for key in ("path", "line", "message"))
        ]
        if findings:
            return findings
        for item in value:
            findings = finding_list(item)
            if findings:
                return findings
    elif isinstance(value, dict):
        for key in ("findings", "review", "comments", "result", "data", "content"):
            if key in value:
                findings = finding_list(value[key])
                if findings:
                    return findings
        for nested in value.values():
            findings = finding_list(nested)
            if findings:
                return findings
    elif isinstance(value, str):
        text = value.strip()
        candidates = [text]
        candidates.extend(re.findall(r"```(?:json)?\s*(.*?)```", text, re.DOTALL | re.IGNORECASE))
        candidates.extend(re.findall(r"\[\s*\{.*?\}\s*\]", text, re.DOTALL))
        for candidate in candidates:
            candidate = candidate.strip()
            try:
                parsed = json.loads(candidate)
            except json.JSONDecodeError:
                continue
            findings = finding_list(parsed)
            if findings:
                return findings
        for line in text.splitlines():
            try:
                parsed = json.loads(line)
            except json.JSONDecodeError:
                continue
            findings = finding_list(parsed)
            if findings:
                return findings
    return []


def normalize(raw):
    text = raw.strip()
    try:
        payload = json.loads(text)
    except json.JSONDecodeError:
        payload = text
    return finding_list(payload)


def main():
    source, destination = sys.argv[1], sys.argv[2]
    with open(source, "r", encoding="utf-8") as handle:
        findings = normalize(handle.read())
    with open(destination, "w", encoding="utf-8") as handle:
        json.dump(findings, handle)


if __name__ == "__main__":
    main()
