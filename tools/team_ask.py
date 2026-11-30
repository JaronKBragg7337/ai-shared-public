# team_ask.py - ask one crew seat one question, save its answer as returned.
#   python tools/team_ask.py <seat> <prompt_file> <out_file>
#   seats: codex (gpt-6.2-sol), codex-luna, grok (grok-4.7, web + X), kimi (K3.1 Pro), deepseek (v4-pro),
#          qwen (local), fable (claude-fable-5-2, high effort)
# Keys are read inside from ~/.secrets/keys.env and never printed. All seats run read-only / no-push.
import os, subprocess, sys, json, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SECRETS = os.path.join(os.path.expanduser("~"), ".secrets", "keys.env")
CLAUDE = os.path.join(os.path.expanduser("~"), ".local", "bin", "claude.exe")
GROK = os.path.join(os.path.expanduser("~"), ".grok", "bin", "grok")


def key(name):
    for line in open(SECRETS, encoding="utf-8-sig"):
        if line.startswith(name + "="):
            return line.split("=", 1)[1].strip().strip('"').strip("'")


def run(cmd, prompt, env=None, timeout=3000, stdin_prompt=True, cwd=ROOT):
    r = subprocess.run(cmd, input=prompt if stdin_prompt else "", text=True, encoding="utf-8", errors="replace",
                       capture_output=True, timeout=timeout, env=env, cwd=cwd, shell=(os.name == "nt" and cmd[0] in ("codex", "kimi")))
    return r.stdout.strip() or ("[no stdout] exit %s: %s" % (r.returncode, r.stderr[-600:]))


def main(seat, pfile, out):
    prompt = open(pfile, encoding="utf-8").read()
    if seat in ("codex", "codex-luna"):
        model = "gpt-6.2-sol" if seat == "codex" else "gpt-6-luna"
        tmp = out + ".raw"
        run(["codex", "--search", "exec", "-m", model, "-c", 'model_reasoning_effort="high"', "-s", "read-only",
             "--skip-git-repo-check", "-C", ROOT, "-o", tmp, "-"], prompt)
        ans = open(tmp, encoding="utf-8", errors="replace").read() if os.path.exists(tmp) else "[codex wrote no answer]"
    elif seat == "grok":
        ans = run([GROK, "-p", prompt, "--max-turns", "60"], "", stdin_prompt=False)
    elif seat == "kimi":
        ans = run(["kimi", "-p", prompt], "", stdin_prompt=False)
    elif seat == "qwen":
        # Jaron 11/29/2026 10:45 PM: "We probably don't need Qwen." Seat dropped from team rounds; not an error, don't retry.
        ans = "[SEAT DROPPED ON PURPOSE] Jaron (11/29/2026 10:45 PM): 'We probably don't need Qwen.' Not an error - do not retry, do not substitute an answer."
    elif seat == "deepseek":
        body = {"model": "deepseek-v4-pro", "temperature": 0.4, "max_tokens": 4000,
                "messages": [{"role": "user", "content": prompt}]}
        req = urllib.request.Request("https://api.deepseek.com/chat/completions", data=json.dumps(body).encode(),
                                     headers={"Content-Type": "application/json", "Authorization": "Bearer " + key("DEEPSEEK_API_KEY")})
        with urllib.request.urlopen(req, timeout=600) as r:
            ans = json.load(r)["choices"][0]["message"]["content"]
    elif seat == "fable":
        env = dict(os.environ, CLAUDE_CODE_OAUTH_TOKEN=key("CLAUDE_CODE_OAUTH_TOKEN"))
        exe = CLAUDE if os.path.exists(CLAUDE) else "claude"
        ans = run([exe, "-p", "--model", "claude-fable-5-2", "--effort", "high", "--permission-mode", "default",
                   "--allowedTools", "Read,Glob,Grep,WebSearch,WebFetch", "--add-dir", ROOT,
                   "--add-dir", r"C:\Users\lilli\Projects"], prompt, env=env)
    else:
        raise SystemExit("unknown seat " + seat)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ans)
    print("wrote", out, len(ans), "chars")


if __name__ == "__main__":
    main(*sys.argv[1:4])
