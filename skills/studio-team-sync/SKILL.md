---
name: studio-team-sync
description: Keep Luau files on disk and a Roblox Studio place in step while other people edit the same place in Team Create, without ever writing over their work. Shows what changed in Studio since last time, takes their scripts to disk, pushes only your own changes, and runs Luau, screenshots, Play and logs from the command line through Studio's built-in MCP server. Use before every task in a shared place, when syncing scripts, or when a collaborator's edits got lost.
---

# Studio team sync

Two small Python files, standard library only, Windows. They talk to the MCP server that ships with Roblox Studio.

**The rule:** what somebody else changed in Studio is never overwritten. It is reported, and you decide.

## Set up once
1. Studio: Assistant settings, turn the MCP server on, open your place.
2. Copy `scripts/studio.example.json` to the project root as `studio.json` and set your folders:
   ```json
   {
     "studio": "My Game",
     "root": "game",
     "areas": {
       "shared": "ReplicatedStorage/MyGame/Shared",
       "server": "ServerScriptService/MyGame"
     }
   }
   ```
   `studio` is a part of the place's name. It is needed when more than one Studio is open. `game/shared/Foo.lua` becomes the ModuleScript `ReplicatedStorage/MyGame/Shared/Foo`; `Foo.server.lua` a Script, `Foo.client.lua` a LocalScript. Point each area at a folder of **your own**, not at a whole service.
3. Add `.studio/` to your `.gitignore`.
4. Keep the bridge running in its own terminal: `python scripts/bridge.py`

## Before every task
```
python studio.py look      # reads only: their changes, new and deleted scripts, objects that came or went, who is here
python studio.py take      # their scripts to disk; your old files are kept in .studio/from_studio
```
Read what changed before you start. Do not restyle, rename or undo their work.

## After your change
```
python studio.py sync      # pushes only scripts that you changed
```

| `sync` says | Meaning | Do |
|---|---|---|
| pushed | only you changed it | nothing |
| changed in Studio | only they changed it | `take` |
| changed on BOTH sides | both did, or it was never synced | `take` puts both versions in `.studio/from_studio`; merge into your file, then `sync --force NAME` |
| deleted in Studio | they removed it | ask them; it stays deleted |

`--force` needs full script paths, one or more. There is no "force everything" on purpose.

## Other commands
```
python studio.py luau file.luau [--dm Edit|Client|Server] [--timeout 60]
python studio.py luau -e "return #workspace:GetChildren()"
python studio.py shot out.jpg [--dm Edit|Client] [--cam x,y,z,lookx,looky,lookz]
python studio.py play | stop | state | log
```

## Limits
- Windows only: it starts `%LOCALAPPDATA%\Roblox\mcp.bat`.
- Scripts only. Parts, meshes and guis are compared by count in `look`, never synced.
- An edit made in the second between comparing and pushing is not seen.
- The bridge listens on 127.0.0.1 only and wants a random token from `token.txt` beside it. Anybody who can read that file can run code in your open place.
