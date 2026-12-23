# OikoBrowser datasets

Descriptions of the datasets on [OikoBrowser](https://oikobrowser.com), and the Claude skill used to manage them.

**This repository holds descriptions and Claude skills only.** Data files stay on the bucket and are never committed.

## Contents

| Path | On GitHub | What it is |
|---|---|---|
| [`datasets/`](datasets/README.md) | yes | Catalogue of public datasets, one README per assembly |
| [`datasets/UPLOADS.md`](datasets/UPLOADS.md) | yes | Log of files uploaded from the bucket, and files waiting |
| [`.claude/skills/oikobrowser-datasets/`](.claude/skills/oikobrowser-datasets/SKILL.md) | yes | Claude skill, helper script and templates |
| `data/` | **no** | Uploaded and waiting files, one folder per batch |
| `private/` | **no** | Catalogue of lab-private datasets |

`.gitignore` is an allowlist: a new kind of file is ignored unless it is added there on purpose.

## Connect Claude Code to OikoBrowser

1. On OikoBrowser, open **API & agents** from the user menu and create a credential. It expires after 30 days unless you choose another lifetime.
2. Save it outside this repository, readable only by you:

   ```bash
   mkdir -p ~/.config/oikobrowser && (umask 077; read -rsp 'Token: ' t && printf %s "$t" > ~/.config/oikobrowser/token)
   ```

3. From this folder, register the server for yourself only:

   ```bash
   claude mcp add --scope local --transport http oikobrowser https://oikobrowser.com/mcp --header "Authorization: Bearer $(cat ~/.config/oikobrowser/token)"
   ```

4. Start a new Claude Code session here. The `oikobrowser` tools and the `oikobrowser-datasets` skill load at startup.

To replace an expired token, repeat step 2, run `claude mcp remove oikobrowser -s local`, then repeat step 3.

## Common tasks

Refresh the catalogue:

```bash
python3 .claude/skills/oikobrowser-datasets/scripts/oiko.py catalog
```

Refresh the upload log:

```bash
python3 .claude/skills/oikobrowser-datasets/scripts/oiko.py log
```

Add data: put the files in `data/<batch>/`, then ask Claude to upload that batch, or follow the [skill](.claude/skills/oikobrowser-datasets/SKILL.md).
