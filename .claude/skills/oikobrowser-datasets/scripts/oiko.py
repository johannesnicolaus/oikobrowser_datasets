#!/usr/bin/env python3
"""OikoBrowser helper: read-only MCP calls, README catalogue refresh, resumable uploads.

  oiko.py call TOOL ['{"json": "arguments"}']
  oiko.py catalog                      refresh datasets/ (public) and private/ (lab-private)
  oiko.py upload data/BATCH/manifest.json         check only, sends nothing
  oiko.py upload data/BATCH/manifest.json --go    reserve, transfer, confirm
  oiko.py index DATASET_ID ID,gene_name,description    gene search index on chosen attributes
  oiko.py log                          list every file in the data/ manifests in datasets/UPLOADS.md

Token: $OIKOBROWSER_AGENT_TOKEN, else ~/.config/oikobrowser/token. Standard library and curl only.
"""
import collections
import datetime
import hashlib
import json
import os
import pathlib
import subprocess
import sys
import tempfile
import urllib.request
import uuid

URL = "https://oikobrowser.com/mcp"
ROOT = pathlib.Path(__file__).resolve().parents[4]
BEGIN, END = "<!-- BEGIN GENERATED: oiko.py catalog -->", "<!-- END GENERATED -->"
MAX_SIZE = 5 * 1024**3


def token():
    value = os.environ.get("OIKOBROWSER_AGENT_TOKEN")
    if not value:
        path = pathlib.Path.home() / ".config/oikobrowser/token"
        if not path.exists():
            sys.exit(f"No token: set OIKOBROWSER_AGENT_TOKEN or create {path} (chmod 600)")
        value = path.read_text()
    return value.strip()


def call(tool, args=None):
    body = {"jsonrpc": "2.0", "id": 1, "method": "tools/call",
            "params": {"name": tool, "arguments": args or {}}}
    request = urllib.request.Request(URL, json.dumps(body).encode(), {
        "Authorization": "Bearer " + token(),
        "Content-Type": "application/json",
        "Accept": "application/json, text/event-stream",
        "MCP-Protocol-Version": "2025-06-18"})
    with urllib.request.urlopen(request, timeout=120) as response:
        reply = json.load(response)
    if "error" in reply:
        raise RuntimeError(f"{tool}: {reply['error']}")
    text = reply["result"]["content"][0]["text"]
    if reply["result"].get("isError"):
        raise RuntimeError(f"{tool}: {text}")
    result = json.loads(text)
    if result.get("status", 200) >= 400:
        raise RuntimeError(f"{tool}: {text}")
    return result["data"]


# ---------- catalogue ----------

def all_datasets():
    rows, page = [], 1
    while True:
        data = call("find_datasets", {"page": page, "page_size": 50})
        rows += data["results"]
        if not data["next"]:
            break
        page += 1
    if len({r["id"] for r in rows}) != data["count"]:
        sys.exit(f"Expected {data['count']} datasets, got {len(rows)}; nothing written. Run again.")
    return sorted(rows, key=lambda r: r["id"])


def size(n):
    if n is None:
        return "unknown"
    for unit in ("B", "KB", "MB", "GB"):
        if n < 1000 or unit == "GB":
            return f"{n:.0f} B" if unit == "B" else f"{n:.1f} {unit}"
        n /= 1000


def cell(value):
    return str(value or "").replace("|", "\\|").replace("\n", " ").replace("<", "&lt;")


def category(row):
    return " / ".join(row["category_path"]) or "Uncategorised"


def total(rows):
    known = [r["size"] for r in rows if r["size"] is not None]
    return sum(known) if known else None


def tables(rows):
    groups = collections.defaultdict(list)
    for row in rows:
        groups[category(row)].append(row)
    out = [f"{len(rows)} datasets, {size(total(rows))}.", ""]
    for name in sorted(groups, key=str.lower):
        out += [f"### {name} ({len(groups[name])})", "",
                "| ID | Name | File | Size | Description |", "|---:|---|---|---:|---|"]
        for r in groups[name]:
            # Never write owner details or storage keys: only the file name is kept.
            out.append(f"| {r['id']} | {cell(r['name'])} | `{cell(r['s3_key'].split('/')[-1])}` "
                       f"| {size(r['size'])} | {cell(r['description'])} |")
        out.append("")
    return "\n".join(out)


def write_block(path, title, block):
    """Replace only the generated block, so hand-written text around it is kept."""
    path.parent.mkdir(parents=True, exist_ok=True)
    text = path.read_text() if path.exists() else f"# {title}\n\n{BEGIN}\n{END}\n"
    if BEGIN not in text or END not in text:
        sys.exit(f"{path}: generated markers missing, not touching it")
    head, tail = text.split(BEGIN, 1)[0], text.split(END, 1)[1]
    path.write_text(f"{head}{BEGIN}\n{block.rstrip()}\n{END}{tail}")


def catalog():
    rows = all_datasets()
    assemblies = {a["name"]: a for a in call("list_assemblies")}
    public = [r for r in rows if r["visibility"] == "public"]
    hidden = [r for r in rows if r["visibility"] != "public"]
    groups = collections.defaultdict(list)
    for row in public:
        groups[row["genome_assembly"]].append(row)
    index = ["| Assembly | Description | Datasets | Size |", "|---|---|---:|---:|"]
    for name in sorted(groups):
        # An assembly may be lab-private even if a dataset on it is public: do not print its title.
        info = assemblies.get(name, {})
        title = info.get("display_name", name) if info.get("is_public") else (name or "No assembly assigned")
        folder = "".join(c if c.isalnum() or c in "._-" else "_" for c in name) or "unassigned"
        write_block(ROOT / "datasets" / folder / "README.md", title, tables(groups[name]))
        index.append(f"| [{folder}]({folder}/README.md) | {cell(title)} | {len(groups[name])} "
                     f"| {size(total(groups[name]))} |")
    index += ["", f"Total: {len(public)} public datasets, {size(total(public))}."]
    write_block(ROOT / "datasets/README.md", "Datasets", "\n".join(index))
    if hidden:
        write_block(ROOT / "private/README.md", "Lab-private datasets (never commit)", tables(hidden))
    print(f"{len(public)} public -> datasets/, {len(hidden)} lab-private -> private/ (not in git)")


# ---------- upload ----------

def transfer(reply, path):
    """Send the file with curl. The OikoBrowser token never goes to external storage."""
    local = reply.get("is_local")
    command = ["curl", "--fail-with-body", "-sS", "-o", "/dev/null"]
    for key, value in (reply.get("fields") or {}).items():
        command += ["--form-string", f"{key}={value}"]
    command += ["-F", f'file=@"{path}"', reply["upload_url"]]
    if not local:
        subprocess.run(command, check=True)
        return
    if not reply["upload_url"].startswith("https://oikobrowser.com/"):
        sys.exit("Refusing to send the token to " + reply["upload_url"])
    with tempfile.NamedTemporaryFile("w") as header:  # keeps the token out of `ps`
        header.write("Authorization: Bearer " + token())
        header.flush()
        subprocess.run(command + ["-H", "@" + header.name], check=True)


def upload(manifest_path, go):
    manifest_path = pathlib.Path(manifest_path).resolve()
    if ROOT / "data" not in manifest_path.parents:
        sys.exit(f"The manifest must be under {ROOT / 'data'}")
    manifest = json.loads(manifest_path.read_text())
    known = {a["name"] for a in call("list_assemblies")}
    jobs = []
    for item in manifest["files"]:
        path = (manifest_path.parent / item["file"]).resolve()
        assembly = item.get("genome_assembly", manifest.get("genome_assembly", ""))
        if not path.is_file():
            sys.exit(f"Missing file: {path}")
        if '"' in str(path) or "\\" in str(path):
            sys.exit(f"Rename the file, unsupported character: {path}")
        if not 0 < path.stat().st_size <= MAX_SIZE:
            sys.exit(f"Size must be 1 byte to 5 GiB: {path}")
        if assembly and assembly not in known:
            sys.exit(f"Unknown assembly {assembly!r}; registered: {sorted(known)}")
        jobs.append((item, path, {
            "file_name": path.name, "file_size": path.stat().st_size, "name": item["name"],
            "genome_assembly": assembly,
            "scientific_metadata": item.get("scientific_metadata", {})}))
        print(f"{item['name']}  <- {path} ({size(path.stat().st_size)}) on {assembly or 'no assembly'}")
    if len({str(path) for _, path, _ in jobs}) != len(jobs):
        sys.exit("The same file is listed twice")
    if not go:
        print("Check passed, nothing sent. Add --go to upload (files arrive as lab-private).")
        return
    # UUIDs are saved before the first request so a lost reply is replayed, not duplicated.
    state_path = manifest_path.with_suffix(".state.json")
    state = json.loads(state_path.read_text()) if state_path.exists() else {
        "upload_batch_id": str(uuid.uuid4()), "files": {}}

    def save():
        temporary = state_path.with_suffix(".tmp")
        temporary.write_text(json.dumps(state, indent=2))
        temporary.replace(state_path)

    for item, path, request in jobs:
        entry = state["files"].setdefault(item["file"], {
            "client_upload_id": str(uuid.uuid4()), "request": request})
        if entry["request"] != request:
            sys.exit(f"{item['file']} changed since it was reserved; use a new batch folder")
        save()
        if not entry.get("done"):
            reply = call("prepare_upload", {**request, "client_upload_id": entry["client_upload_id"],
                                            "upload_batch_id": state["upload_batch_id"]})
            entry["dataset_id"] = reply["dataset"]["id"]
            save()
            if not reply.get("complete"):
                transfer(reply, path)
                call("confirm_upload", {"dataset_id": entry["dataset_id"],
                                        "file_size": request["file_size"]})
            entry["done"] = True
            entry["uploaded"] = datetime.date.today().isoformat()
            save()
        extra = {k: item[k] for k in ("description", "tags", "category") if k in item}
        if extra and entry.get("metadata") != extra:
            call("update_metadata", {"dataset_id": entry["dataset_id"], "metadata": extra})
            entry["metadata"] = extra
            save()
        print(f"done: dataset {entry['dataset_id']}  {item['name']}")


# ---------- upload log ----------

def md5(path):
    digest = hashlib.md5()
    with open(path, "rb") as handle:
        for block in iter(lambda: handle.read(1 << 22), b""):
            digest.update(block)
    return digest.hexdigest()


def log():
    """Public log: name, file, size, MD5 and status only. No descriptions, bucket paths or users."""
    out, count = [], collections.Counter()
    for folder in sorted(p for p in (ROOT / "data").iterdir() if p.is_dir()):
        rows = []
        for manifest_path in sorted(folder.glob("manifest*.json")):
            if manifest_path.name.endswith(".state.json"):
                continue
            manifest = json.loads(manifest_path.read_text())
            state_path = manifest_path.with_suffix(".state.json")
            state = json.loads(state_path.read_text())["files"] if state_path.exists() else {}
            for item in manifest["files"]:
                path, entry = folder / item["file"], state.get(item["file"], {})
                done = entry.get("done")
                count["uploaded" if done else "waiting"] += 1
                status = (f"uploaded {entry['uploaded']}" if done
                          else "waiting: " + manifest.get("waiting_for", "upload"))
                if "superseded_by" in item:
                    status += f", superseded by {item['superseded_by']}"
                rows.append((item["name"], f"| {entry['dataset_id'] if done else ''} | {cell(item['name'])} "
                             f"| `{cell(item['file'])}` | {size(path.stat().st_size)} | `{md5(path)}` | {status} |"))
        if rows:
            out += [f"### {folder.name} ({len(rows)})", "",
                    "| ID | Name | File | Size | MD5 | Status |", "|---:|---|---|---:|---|---|"]
            out += [row for _, row in sorted(rows)] + [""]
    head = [f"{count['uploaded']} files uploaded, {count['waiting']} waiting.", ""]
    write_block(ROOT / "datasets/UPLOADS.md", "Uploads and available files", "\n".join(head + out))
    print(dict(count))


def index(dataset_id, attributes):
    """Same job as prepare_index, but with a choice of attributes, which the MCP tool does not offer."""
    request = urllib.request.Request(
        f"https://oikobrowser.com/api/datasets/{int(dataset_id)}/build-annotation-search-index/",
        json.dumps({"attributes": attributes.split(",")}).encode(),
        {"Authorization": "Bearer " + token(), "Content-Type": "application/json"})
    with urllib.request.urlopen(request, timeout=120) as response:
        print(json.dumps(json.load(response), indent=2))


if __name__ == "__main__":
    args = sys.argv[1:]
    if args[:1] == ["call"] and len(args) in (2, 3):
        print(json.dumps(call(args[1], json.loads(args[2]) if len(args) == 3 else {}), indent=2))
    elif args == ["catalog"]:
        catalog()
    elif args == ["log"]:
        log()
    elif args[:1] == ["index"] and len(args) == 3:
        index(args[1], args[2])
    elif args[:1] == ["upload"] and len(args) in (2, 3) and args[2:] in ([], ["--go"]):
        upload(args[1], len(args) == 3)
    else:
        sys.exit(__doc__)
