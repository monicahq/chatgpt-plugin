#!/usr/bin/env python3
"""Check the local package and rebuild its draft ZIP without network access."""

from pathlib import Path
import json
import re
import struct
from urllib.parse import urlsplit
import zipfile


def check(condition, message):
    if not condition:
        raise ValueError(message)


def https_url(value):
    parsed = urlsplit(value)
    return parsed.scheme == "https" and bool(parsed.hostname) and not parsed.username and not parsed.password


root = Path(__file__).resolve().parent
source = root / "monica"
manifest = json.loads((source / "plugin.json").read_text())
mcp = json.loads((source / "mcp.json").read_text())
check(manifest["$schema"] == "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json", "Manifest schema")
check(mcp["$schema"] == "https://agent-plugins.org/schemas/1.0.0/mcp.schema.json", "MCP schema")
check(manifest["name"] == "monica", "Preserve plugin identity")
check(re.fullmatch(r"\d+\.\d+\.\d+", manifest["version"]), "Version must use SemVer")
ext = manifest["extensions"]["com.openai"]
ui = ext["interface"]
check("apps" not in manifest and "apps" not in ext, "Public ZIP cannot contain app bindings")
for key, limit in [("displayName", 30), ("shortDescription", 30), ("longDescription", 4000), ("developerName", 80)]:
    check(isinstance(ui[key], str) and 0 < len(ui[key]) <= limit, key)
check(ui["category"] == "Productivity", "Category")
for key in ["websiteURL", "supportURL", "privacyPolicyURL", "termsOfServiceURL"]:
    check(https_url(ui[key]) and len(ui[key]) <= 1024, key)
for key in ["brandColor", "brandColorDark"]:
    check(re.fullmatch(r"#[0-9a-fA-F]{6}", ui[key]), key)
prompts = ui["defaultPrompt"]
check(1 <= len(prompts) <= 3 and len(set(" ".join(p.split()) for p in prompts)) == len(prompts), "Starter prompts")
check(all(isinstance(p, str) and 0 < len(p) <= 128 and "\n" not in p for p in prompts), "Starter prompt limits")
check(ext["publication"]["countries"] == [], "All available countries")
check(ext["review"]["commerce"] is False, "No commerce")
cases = ext["review"]["test_cases"]
check(len(cases["positive"]) == 5 and len(cases["negative"]) == 3, "Five positive and three negative cases")
for kind, entries in cases.items():
    for case in entries:
        for key in ["description", "prompt"] + (["tools_triggered", "expected_behavior"] if kind == "positive" else []):
            check(isinstance(case[key], str) and 0 < len(case[key]) <= 4000, "Review case " + key)
video = ext["review"].get("demo_recording_url")
if video is not None:
    check(https_url(video), "Demo must have a real HTTPS URL; verify playback separately")

server = mcp["mcpServers"]["monica"]
check(server["type"] == "streamable-http" and server["url"] == "https://my.monicahq.com/mcp", "Remote MCP")
check(not server.get("headers"), "No credentials in headers")
check(server["extensions"]["com.openai"]["auth"] == {
    "type": "oauth", "client": {"mode": "dcr"}, "baseScopes": ["mcp:use"],
    "authorizationUrl": "https://my.monicahq.com/oauth/authorize",
    "tokenUrl": "https://my.monicahq.com/oauth/token",
    "registrationUrl": "https://my.monicahq.com/oauth/register"
}, "OAuth DCR configuration")

for key in ["logo", "logoDark", "composerIcon", "composerIconDark"]:
    relative = ui[key]
    path = (source / relative).resolve()
    check(relative.startswith("./") and path.is_relative_to(source.resolve()), "Contained icon path")
    data = path.read_bytes()
    check(data[:8] == b"\x89PNG\r\n\x1a\n", "PNG icon")
    width, height = struct.unpack(">II", data[16:24])
    check(256 <= width == height <= 4096 and len(data) <= 5 * 1024 * 1024, "Icon dimensions and size")

skills = sorted((source / "skills").glob("*/SKILL.md"))
check(bool(skills), "At least one skill must be packaged")
skill_files = set()
for skill in skills:
    text = skill.read_text()
    check(text.startswith("---\n"), "Skill frontmatter: " + str(skill))
    frontmatter = text.split("---", 2)[1]
    check("name: " + skill.parent.name + "\n" in frontmatter, "Skill name: " + str(skill))
    check("description:" in frontmatter, "Skill description: " + str(skill))
    check(len(skill.read_bytes()) <= 1024 * 1024, "Skill size")
    for component in skill.parent.rglob("*"):
        check(not component.is_symlink(), "Skill symlinks are excluded")
        if not component.is_file() or component.name == ".DS_Store":
            continue
        relative = component.relative_to(skill.parent).as_posix()
        check(relative in {"SKILL.md", "agents/openai.yaml"} or
              (relative.startswith(("references/", "assets/")) and component.suffix == ".md"),
              "Unexpected skill component: " + relative)
        skill_files.add(component.relative_to(source).as_posix())
    for target in re.findall(r"\]\(([^)]+)\)", text):
        if not urlsplit(target).scheme:
            reference = (skill.parent / target).resolve()
            check(reference.is_relative_to(source.resolve()) and reference.is_file(), "Skill reference: " + target)
expected = {
    "plugin.json", "mcp.json", "assets/icon.png", "assets/icon-dark.png"
} | skill_files
files = []
for path in source.rglob("*"):
    check(not path.is_symlink(), "Symlinks are excluded")
    if path.is_file():
        if path.name == ".DS_Store":
            continue
        check(path.relative_to(source).as_posix() in expected, "Unexpected package file: " + str(path))
        files.append(path)
check({p.relative_to(source).as_posix() for p in files} == expected, "Complete package inventory")
archive = root / ("monica-" + manifest["version"] + "-draft.zip")
with zipfile.ZipFile(archive, "w", zipfile.ZIP_DEFLATED) as output:
    for path in sorted(files):
        output.write(path, path.relative_to(source).as_posix())
with zipfile.ZipFile(archive) as output:
    check(output.testzip() is None, "ZIP integrity")
    check(set(output.namelist()) == expected, "ZIP inventory")
    for path in files:
        check(output.read(path.relative_to(source).as_posix()) == path.read_bytes(), "ZIP/source mismatch")
print("Created and inspected:", archive)
print("Files:", len(files), "| Bytes:", archive.stat().st_size)
print("Local structural checks passed; this is not portal validation.")
print("Review-case execution and reviewer access must still be verified.")
print("Video URL:", video if video else "Missing — add after recording and hosting the real demonstration.")
