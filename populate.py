import json
from pathlib import Path

checks = json.load(open("checks.json"))
index = []
for check in checks.values():
    slug = check["id"].replace("/", "__")
    fp = Path(slug).with_suffix(".md")
    fp.parent.mkdir(parents=True, exist_ok=True)
    if check["proposal"]:
        if len(check["proposal"]) > 1:
            proposals = (
                "## Proposals\n\n"
                + ("\n".join(["* " + p for p in check["proposal"]]))
                + "\n"
            )
        else:
            proposals = (
                "## Proposal\n\n" + ("\n".join(["* " + check["proposal"][0]])) + "\n"
            )
    else:
        proposals = ""
    profiles = "\n".join(
        [
            f"* {profile[0]['name']} (in section '{profile[0]['section']}')\n"
            for profile in check["profiles"]
        ]
    )
    md = f"""
# {check["title"].strip()}

### `{check["id"]}`

* *Applies to*: {check["applies_to"]}
* *Fontspector can hotfix?*: {check["can_fix"] and "yes" or "no"}
* *Fontspector can fix sources?*: {check["can_fix_source"] and "yes" or "no"}

## Rationale

{check["rationale"]}

{proposals}

## Profiles

{profiles}

<!---
The above information is automatically generated from the checks registry.
Any user-contributed information about this check should be added below this comment.
-->
"""

    with open(fp, "w") as f:
        f.write(md)

    index.append(f"* [{check['title'].strip()}]({slug}) (`{check['id']}`)\n")

index = "\n".join(sorted(index))

with open("index.md", "w") as f:
    f.write(
        f"""# List of checks

{index}
"""
    )
