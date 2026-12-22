"""Refuses two kinds of shell command, in both clients (Codex ignores "ask"). shlex splits the command into words; this
is no shell: what a variable, an alias or a script hides is not seen."""
import json, os, re, shlex, shutil, subprocess, sys, tempfile

INSTEAD = 'If the person asked for this, give them the command to run themselves; otherwise use '
KILL = ('Killing by pattern can stop processes of other agents. ' + INSTEAD + '`kill <PID you started>`, a literal positive '
        'number, never a group, pkill, killall, a name or a $(pgrep ...) substitution.')
STASH = "A bare stash takes other writers' edits. " + INSTEAD + '`git stash push -- <paths>`.'
WRAPPERS = {'sudo', 'env', 'command', 'nohup', 'time', 'exec', 'builtin', 'nice', 'setsid', '{', '$'}


def base(word):
    return word.rpartition('/')[2]


def heredoc(m):  # its text is data, unless a shell reads it
    return m[1] + m[4] + ('\n' + m[5] if re.search(r'\b(ba|da|z|s)?sh\b', m[1] + m[4]) else '')


def commands(text):
    """The simple commands of a command line, each a list of words."""
    text = re.sub(r'''^(.*)<<-?\s*(['"]?)(\w+)\2(.*)\n((?:.*\n)*?)\s*\3$''', heredoc, text, flags=re.M)
    text = re.sub(r'(?<=[^\s;|&()])#', '_', text.replace('\\\n', ' '))  # shlex would start a comment inside a word
    text = re.sub(r'(?<![^\s;|&()])\d+(?=[<>])', '', text)  # the descriptor of a redirection is no word
    lex = shlex.shlex(text.replace('\n', '\n\n'), posix=True, punctuation_chars=';|&()<>`\n')  # a comment takes one newline
    lex.whitespace, lex.whitespace_split = ' \t\r', True
    try:
        tokens = list(lex)
    except ValueError:  # an open quote: read the words without quoting
        return commands(re.sub(r'''['"\\]''', ' ', text))
    found, target = [[]], False
    for token in tokens:
        if target:
            target = False  # the file of a redirection
        elif not set(token) <= set(';|&()<>`\n'):
            found[-1].append(token)
            inner = re.search(r'\$\(|`', token)  # a substitution inside double quotes
            if inner:
                found[-1:-1] = commands(token[inner.end():])
        elif set(token) & set('<>') and '(' not in token:
            target = True
        else:
            found[-1] += ['$'] if '`' in token else []
            found.append([])
    return found


def refusal(words):
    while words and ('=' in words[0] or base(words[0]) in WRAPPERS):
        words = words[1:]
    name, args = base(words[0]) if words else '', words[1:]
    if name == 'timeout':
        while args and args[0].startswith('-'):
            args = args[2 if args[0] in ('-k', '-s', '--kill-after', '--signal') else 1:]
        return refusal(args[1:])
    if name in ('sh', 'bash', 'dash', 'zsh'):
        script = next((i + 1 for i, a in enumerate(args) if re.fullmatch(r'-\w*c', a)), len(args))
        return next(filter(None, map(refusal, commands(' '.join(args[script:script + 1])))), None)
    if name in ('pkill', 'killall') or name == 'xargs' and {'kill', 'pkill', 'killall'} & set(map(base, args)):
        return KILL
    if name == 'kill' and not (args and args[0] in ('-l', '-L', '-h', '--help', '--list', '--table')):
        if args and args[0].startswith('-'):
            args = args[2 if args[0] in ('-s', '-n', '--signal') else 0 if args[0] == '--' else 1:]
        args = args[1:] if args[:1] == ['--'] else args
        return None if all(re.fullmatch(r'[1-9]\d*', a) for a in args) else KILL
    if name == 'git':
        while args and args[0].startswith('-'):
            args = args[2 if args[0] in ('-C', '-c', '--git-dir', '--work-tree', '--namespace') else 1:]
        if args[:1] == ['stash'] and (len(args) == 1 or args[1].startswith('-') or args[1] in ('push', 'save')):
            return None if args[1:2] != ['save'] and '--' in args[1:-1] else STASH
    return None


def answer(payload):
    try:
        hook = json.loads(payload)
        command = hook['tool_input']['command'] if hook['hook_event_name'] == 'PreToolUse' else ''
    except (ValueError, KeyError, TypeError):
        return ''
    reason = next(filter(None, map(refusal, [command] if isinstance(command, list) else commands(command))), None)
    return reason and json.dumps({'hookSpecificOutput': {
        'hookEventName': 'PreToolUse', 'permissionDecision': 'deny', 'permissionDecisionReason': reason}}) or ''


CASES = {
    KILL: ['pkill -f foo', 'pkill node', 'killall node', 'kill $(pgrep -f foo)', 'kill `pgrep foo`', 'kill $PID', 'kill -9 $(pidof x)',
           'kill 12 node', 'pgrep foo | xargs kill', 'pgrep foo | xargs -r kill -9', 'sudo pkill foo', 'cd /x && pkill foo',
           'true; killall x', 'FOO=1 pkill x', '/usr/bin/pkill x', 'timeout 5 pkill x', 'timeout -k 1 -s KILL 5s kill $PID',
           'timeout --signal=KILL 5 killall x', '/usr/bin/timeout 5 pkill x', 'kill 0', 'kill -9 0', 'kill 12 0', 'kill 00',
           'kill -TERM -1234', 'kill -9 -- -1', 'kill "$(pgrep foo)"', 'echo "$(pkill x)"', 'bash -c "cd x; pkill y"', ['bash', '-lc', 'pkill x'],
           'cd x\npkill y', "ls # don't\npkill x # it's", 'echo a#b; pkill x', "cat <<EOF\ndon't\nEOF\npkill x; echo 'a'",
           'bash <<EOF\npkill x\nEOF', '{ pkill x; }', 'echo > log; pkill x', 'kill 12 > log $PID', '2>/dev/null kill 0', 'kill 0 2>&1', "echo don't; pkill x"],
    STASH: ['git stash', 'git stash push', 'git stash -u', 'git stash save wip', 'git stash push -m wip', 'git stash push -u',
            'git stash push --', 'git -C /x stash', 'cd x && git stash', 'git stash --include-untracked', 'git stash push -m wip --',
            'git stash push -m "wip -- a"', "git stash push -m 'wip -- a'", 'git stash push -m "wip" --', 'git stash save "a -- b"',
            'git stash save -- file', 'git stash 2>&1', 'git stash push -- 2>/dev/null', ['git', 'stash', 'push', '-m', 'wip -- a'], 'git -C "/project folder" stash'],
    None: ['kill 1234', 'kill -9 1234', 'kill -TERM 12 34', 'kill -s TERM 1234', 'kill -l', 'kill 12 2>/dev/null', 'kill 12 2>&1',
           'kill -0 12', 'kill -- 12', 'timeout 5 kill 12', 'timeout -k 1 5 make', 'git stash push -- a b', 'git stash push -m wip -- a',
           'git stash push -u -- a', 'git stash push --include-untracked -- a', 'git -C /x stash push -- a', 'timeout 5 git stash push -- a',
           'git stash push -m "wip" -- "a b"', "git stash push -m 'x -- y' -- a", 'git stash push -- "a"', 'git stash push -m "a; b" -- file',
           ['git', 'stash', 'push', '-m', 'wip', '--', 'a b'], 'git stash push \\\n  -- a', 'git stash pop', 'git stash list',
           'git stash show -p', 'git stash drop', 'git stash apply stash@{0}', 'git status', 'git commit -m "pkill is refused"',
           'git commit -m "a; pkill b"', 'ls | grep kill', 'echo killall', 'pgrep -f foo', 'make kill', 'git log && kill 7',
           "cat > notes <<'EOF'\npkill x\nEOF", 'ls > pkill'],
}


def check():
    def run(payload, **env):
        out = subprocess.run(['/bin/sh', sys.argv[0].removesuffix('.py') + '.sh'], input=payload, capture_output=True, text=True, **env).stdout
        return out and json.loads(out)['hookSpecificOutput']['permissionDecisionReason'] or None

    def call(event='PreToolUse', **tool_input):
        return json.dumps({'hook_event_name': event, 'tool_name': 'Bash', 'tool_input': tool_input})

    failed = [c for reason, cases in CASES.items() for c in cases if run(call(command=c)) != reason]
    failed += [p for p in (call('PostToolUse', command='pkill x'), call(file_path='/x'), 'not json') if run(p)]
    with tempfile.TemporaryDirectory() as path:  # without python3
        os.symlink(shutil.which('cat'), f'{path}/cat')
        failed += [] if 'needs python3' in (run(call(command='ls'), env={'PATH': path}) or '') else ['allows without python3']
    return failed


if sys.argv[1:] == ['--check']:
    failures = check()
    print('\n'.join(f'FAIL: {f}' for f in failures) or 'ok')
    sys.exit(bool(failures))
print(answer(sys.stdin.read()), end='')
