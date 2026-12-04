# team_ask.py - ask one crew seat one question, save its answer as returned.
#   python tools/team_ask.py <seat> <prompt_file> <out_file> [--method]
#   seats: codex (gpt-6.2-sol), codex-luna, grok (grok-4.7, web + X), kimi (K3.1 Pro), deepseek (v4-pro),
#          qwen (local), fable (claude-fable-5-2, high effort)
# Keys are read inside from ~/.secrets/keys.env and never printed. All seats run read-only / no-push.
# --method (11/30/2026): put Jaron's Layer-Cancel-Merge method in front of the prompt: the text of
#   research/jaron-method/METHOD.md + `mechanisms.py brief` records for the prompt's first 200 characters.
#   The exact prompt sent is saved as <out_file>.prompt.md. Grok and Kimi take the prompt on the command line, which
#   Windows caps (~32K chars; ~8K through cmd for kimi), so with --method they get a one-line pointer to that file.
#   Skipped on the Sapling route: METHOD.md is a reasoning tool, not training data (Sapling: no Claude/OpenAI text).
import os, subprocess, sys, json, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SECRETS = os.path.join(os.path.expanduser("~"), ".secrets", "keys.env")
CLAUDE = os.path.join(os.path.expanduser("~"), ".local", "bin", "claude.exe")
GROK = os.path.join(os.path.expanduser("~"), ".grok", "bin", "grok")
METHOD_MD = os.path.join(ROOT, "research", "jaron-method", "METHOD.md")
MECHANISMS = os.path.join(ROOT, "tools", "mechanisms.py")
ARGV_SAFE = {"grok": 30000, "kimi": 7000}  # longest prompt passed as a command-line argument (Windows limits)


def key(name):
    for line in open(SECRETS, encoding="utf-8-sig"):
        if line.startswith(name + "="):
            return line.split("=", 1)[1].strip().strip('"').strip("'")


def run(cmd, prompt, env=None, timeout=3000, stdin_prompt=True, cwd=ROOT):
    r = subprocess.run(cmd, input=prompt if stdin_prompt else "", text=True, encoding="utf-8", errors="replace",
                       capture_output=True, timeout=timeout, env=env, cwd=cwd, shell=(os.name == "nt" and cmd[0] in ("codex", "kimi")))
    return r.stdout.strip() or ("[no stdout] exit %s: %s" % (r.returncode, r.stderr[-600:]))


def kimi_out(ans):
    """12/3/2026: Kimi's plan lapsed 12/2; Jaron 12/3 4:37 PM: no funds for even the $19 tier, "we will have to do without Kimi for
    now". A lapse answer says so plainly (not an error to retry, no stand-in answer). Heals itself: once Kimi runs, its answer passes."""
    if "failed to run prompt" not in ans:
        return ans
    try:
        import glob
        newest = max(glob.glob(os.path.expanduser(r"~\.kimi-code\sessions\**\wire.jsonl"), recursive=True), key=os.path.getmtime)
        if "does not have access to Kimi Code" in open(newest, encoding="utf-8", errors="replace").read()[-20000:]:
            return ("[SEAT OUT: Kimi's plan lapsed 12/2/2026. Jaron 12/3: no funds right now, do without Kimi for now. "
                    "Not an error to retry; do not substitute another AI's answer as Kimi's.]")
    except Exception:
        pass
    return ans


def method_preamble(prompt):
    """METHOD.md + the mechanism library's top matches for the prompt's first 200 characters."""
    method = open(METHOD_MD, encoding="utf-8-sig").read()
    words = " ".join(prompt[:200].split()) or "method"
    r = subprocess.run([sys.executable, MECHANISMS, "brief", "--no-method", words], text=True, encoding="utf-8",
                       errors="replace", capture_output=True, timeout=120, cwd=ROOT,
                       env=dict(os.environ, PYTHONIOENCODING="utf-8"))
    if r.returncode == 0 and r.stdout.strip():
        brief = r.stdout.strip()
    else:
        brief = "[mechanism library brief failed, exit %s: %s]" % (r.returncode, (r.stderr or "")[-300:].strip())
    return ("=== Use Jaron's Layer-Cancel-Merge method for this task (research/jaron-method/METHOD.md) ===\n\n"
            + method.strip() + "\n\n" + brief + "\n\n=== The task ===\n\n")


def main(seat, pfile, out, method=False):
    prompt = open(pfile, encoding="utf-8").read()
    sapling = seat == "kimi-sapling" or (seat == "kimi" and "sapling" in os.path.basename(pfile).lower())
    if method and sapling:
        print("--method skipped: Sapling route (METHOD.md is not training data; no Claude/OpenAI text for Sapling)",
              file=sys.stderr)
        method = False
    if method:
        prompt = method_preamble(prompt) + prompt
        pmd = os.path.abspath(out + ".prompt.md")
        with open(pmd, "w", encoding="utf-8") as f:
            f.write(prompt)
        print("--method: prompt with the method is %d chars, saved to %s" % (len(prompt), pmd))
        if seat in ARGV_SAFE and len(prompt) > ARGV_SAFE[seat]:
            prompt = ("Your full task is in this file: %s\nRead the whole file first (it is long: the method, then "
                      "mechanism records, then the task at the end), then do the task. Answer as plain text." % pmd)
    if seat in ("codex", "codex-luna"):
        model = "gpt-6.2-sol" if seat == "codex" else "gpt-6-luna"
        tmp = out + ".raw"
        run(["codex", "--search", "exec", "-m", model, "-c", 'model_reasoning_effort="high"', "-s", "read-only",
             "--skip-git-repo-check", "-C", ROOT, "-o", tmp, "-"], prompt)
        ans = open(tmp, encoding="utf-8", errors="replace").read() if os.path.exists(tmp) else "[codex wrote no answer]"
    elif seat == "grok":
        ans = run([GROK, "-p", prompt, "--max-turns", "60"], "", stdin_prompt=False)
    elif sapling:
        # Jaron 11/29/2026 11:57 PM: a fresh Kimi chat each time = "a new trainer every session". Sapling work always
        # resumes ONE standing trainer session (state/sapling-trainer-session.txt), run from Sapling's own folder.
        sid = open(os.path.join(ROOT, "state", "sapling-trainer-session.txt"), encoding="utf-8").read().strip()
        ans = kimi_out(run(["kimi", "-S", sid, "-p", prompt], "", stdin_prompt=False, cwd=r"C:\Users\lilli\Projects\sapling"))
    elif seat == "kimi":
        ans = kimi_out(run(["kimi", "-p", prompt], "", stdin_prompt=False))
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
    argv = sys.argv[1:]
    use_method = "--method" in argv
    argv = [a for a in argv if a != "--method"]
    main(*argv[:3], method=use_method)
