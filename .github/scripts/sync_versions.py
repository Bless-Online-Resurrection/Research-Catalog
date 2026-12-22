"""Publish the public version ledger; never copy private receipts or logs."""
import argparse
import base64
from datetime import datetime, timezone, timedelta
import json
import os
from pathlib import Path
import re
import subprocess
import uuid

REPO = Path(__file__).resolve().parents[2]
CANONICAL = Path('G:/Мой диск/Каталог исследований')
JOURNAL = Path('G:/Мой диск/Bless Online Resurrection/BUILD-QA-LOG.md')
PAGE = Path('исследования/Ход восстановления Bless Online.html')
MSK = timezone(timedelta(hours=3))
REGISTRY = re.compile(r'(<script id="release-registry" type="application/json">)(.*?)(</script>)', re.S)
OWNED = ('versions.json', 'version-notes.json', str(PAGE).replace('\\', '/'), 'assets/bless-versions.css',
         'assets/bless-versions-render.js', '.github/scripts/sync_versions.py', 'README.md')


def write(path, content):
    if path.exists() and path.read_text(encoding='utf-8-sig') == content:
        return False
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(path.suffix + '.versions-tmp')
    temporary.write_text(content, encoding='utf-8')
    temporary.replace(path)
    return True


def clean(text):
    text = re.sub(r'\[([^\]]+)\]\([^\n]*?\)', r'\1', text)
    text = re.sub(r'(?:file:///|/?[A-Z]:[/\\])\S+', '', text)
    return re.sub(r'\s+', ' ', re.sub(r'[*`]', '', text)).strip(' .-')


def journal_rows():
    text = JOURNAL.read_text(encoding='utf-8-sig')
    sections = re.split(r'^## ', text, flags=re.M)[1:]
    for section in sections:
        heading, _, body = section.partition('\n')
        match = re.search(r'(\d{1,2})\.(\d{2})\.(202\d)', heading)
        if match:
            day, month, year = map(int, match.groups())
        else:
            match = re.search(r'(\d{1,2}) декабря (202\d)', heading)
            if not match:
                continue
            day, year = map(int, match.groups()); month = 12
        date = f'{year:04}-{month:02}-{day:02}'
        if date < '2026-12-04':
            continue  # Preserve the already curated historical registry.
        time = re.search(r'\b(\d{1,2}:\d{2})(?::\d{2})?', heading)
        time = time[1].zfill(5) if time else ''
        receipts = re.findall(r'\]\((<?/?[A-Z]:[^)\n<>]*receipt\.json>?)\)', body)
        if not receipts:
            continue  # Research/drafts are not inferred to be installed.
        receipt_path = Path(receipts[0].strip('<>').lstrip('/'))
        if receipt_path.name == 'build-receipt.json' or not receipt_path.is_file():
            continue
        receipt = json.loads(receipt_path.read_text(encoding='utf-8-sig'))
        if receipt.get('installed') is False:
            continue
        # A journal entry explicitly says installed; receipt is the source of
        # identity/time only. Its raw content is never published.
        if not re.search(r'установлен|установлено|установлены', body[:1400], re.I):
            continue
        client = re.search(r'клиент\s*`?(\d+)', heading, re.I)
        kind = 'launcher' if re.search(r'лаунчер|launcher', heading, re.I) and not re.search(r'установлен (?:диагностический )?сервер', body[:1800],re.I) else (
            'client' if client and not re.search(r'сервер', heading, re.I) and not re.search(r'`[a-f0-9]{8}`', heading) else 'server')
        candidates = re.findall(r'(?<![a-f0-9])([a-f0-9]{40})(?![a-f0-9])', body[:1200])
        head = candidates[0] if candidates else receipt.get('head') or receipt.get('commit') or ''
        # Launcher-Current receipts are mutable: an older journal section
        # must retain its own version/date rather than the newest receipt's.
        stamp = receipt.get('installed_utc')
        if stamp and (not head or head in (receipt.get('head'),receipt.get('commit'))):
            stamp = datetime.fromisoformat(stamp.replace('Z', '+00:00')).astimezone(MSK)
            date, time = stamp.strftime('%Y-%m-%d'), stamp.strftime('%H:%M')
        if not isinstance(head, str) or not re.fullmatch(r'[a-f0-9]{8,40}', head):
            short = re.search(r'`([a-f0-9]{8,40})`|сервер\s*([a-f0-9]{8})', heading)
            head = next((v for v in short.groups() if v), '') if short else ''
        identity = head if kind != 'client' else (client[1] if client else head)
        if not identity:
            identity = date + '-' + time.replace(':', '')
        # Configuration-only updates of the same client remain separate events.
        suffix = '-config-' + date + '-' + time.replace(':', '') if 'настройка F' in heading else ''
        label = {'server':'Сервер ', 'client':'Клиент ', 'launcher':'Лаунчер '}[kind] + identity[:8]
        if suffix:
            label += ' — настройка F'
        items = []
        column = 0
        for line in body.splitlines():
            if line.startswith('|') and not re.match(r'^\|\s*[-:]', line):
                cells = line.strip('|').split('|')
                first = clean(cells[0]) if cells else ''
                if first in ('Пакет','Правка','Изменение','Задача/PR','Задача / PR'):
                    column = 1 if first.startswith('Задача') else 0
                    continue
                if len(cells)>column and clean(cells[column]):
                    items.append(clean(cells[column]))
            elif re.match(r'^- \*\*(Изменение|Что изменено|Реализовано)', line):
                items.append(clean(re.sub(r'^- \*\*[^*]+\*\*\s*', '', line)))
        if not items:
            items = [clean(x[4:]) for x in body.splitlines() if x.startswith('### ')]
        if not items:
            items = ['Состав выпуска уточняется по журналу.']
        yield dict(id=kind+'-'+identity+suffix, label=label, date=date, time=time,
                   kind=kind, status='installed', items=list(dict.fromkeys(items)),
                   managed_by='build-journal', scope='Установка зафиксирована в журнале выпусков. Игровая приёмка учитывается отдельно.')


def update_page(root, releases):
    path = root / PAGE
    text = path.read_text(encoding='utf-8')
    data = json.dumps(releases, ensure_ascii=False, separators=(',', ':')).replace('<', '\\u003c')
    text, count = REGISTRY.subn(lambda m:m[1]+data+m[3], text)
    if count != 1:
        raise RuntimeError('Expected exactly one existing release registry')
    start = text.index('function renderReleases()')
    end = text.index('renderReleases();fields.', start)
    renderer = (REPO/'assets/bless-versions-render.js').read_text(encoding='utf-8')
    text = text[:start] + renderer + text[end:]
    css = '<link rel="stylesheet" href="../assets/bless-versions.css">'
    if css not in text:
        text = text.replace('</head>', css+'</head>', 1)
    changed = write(path, text)
    for name in ('bless-versions.css', 'bless-versions-render.js'):
        write(root/'assets'/name, (REPO/'assets'/name).read_text(encoding='utf-8'))
    write(root/'versions.json', json.dumps(releases, ensure_ascii=False, indent=2)+'\n')
    return changed


def git(*args, env=None):
    return subprocess.check_output(['git', '-c', 'core.quotePath=false', '-c', 'core.hooksPath=J:/Relocated/Temp/Bless-Performance-No-Hooks', *args], cwd=REPO, text=True, encoding='utf-8',env=env).strip()


def api(endpoint, payload=None, method=None):
    command=['gh','api','repos/Bless-Online-Resurrection/Research-Catalog/'+endpoint]
    temporary=None
    try:
        if payload is not None:
            temporary=Path('J:/Relocated/Temp')/('bless-versions-'+uuid.uuid4().hex+'.json')
            temporary.write_text(json.dumps(payload,ensure_ascii=False),encoding='utf-8')
            command+=['--input',str(temporary)]
        if method: command+=['--method',method]
        return json.loads(subprocess.check_output(command,cwd=REPO,text=True,encoding='utf-8'))
    finally:
        if temporary is not None: temporary.unlink(missing_ok=True)


def api_push(base, head):
    """Git data transport when github.com is down but api.github.com works.

    Publish exactly the locally committed objects, with no force or merge.
    A changed remote or different Git object identity stops publication.
    """
    if api('git/ref/heads/main')['object']['sha']!=base:
        raise RuntimeError('Catalog changed remotely; no API overwrite')
    entries=[]
    changed=git('diff','--name-only',base,head).splitlines()
    if set(changed)-set(OWNED): raise RuntimeError('Unrelated publication paths')
    for name in changed:
        blob=git('rev-parse',head+':'+name)
        data=subprocess.check_output(['git','show',head+':'+name],cwd=REPO)
        result=api('git/blobs',dict(content=base64.b64encode(data).decode('ascii'),encoding='base64'))
        if result['sha']!=blob: raise RuntimeError('GitHub blob differs from committed bytes')
        entries.append(dict(path=name,mode='100644',type='blob',sha=blob))
    tree=api('git/trees',dict(base_tree=git('rev-parse',base+'^{tree}'),tree=entries))
    if tree['sha']!=git('rev-parse',head+'^{tree}'):
        raise RuntimeError('GitHub tree differs from committed files')
    fields=git('show','-s','--format=%an%n%ae%n%aI%n%cn%n%ce%n%cI',head).splitlines()
    commit=api('git/commits',dict(message=git('show','-s','--format=%B',head)+'\n',tree=tree['sha'],parents=[base],
        author=dict(name=fields[0],email=fields[1],date=fields[2]),
        committer=dict(name=fields[3],email=fields[4],date=fields[5])))
    if commit['sha']!=head: raise RuntimeError('GitHub commit differs; remote branch unchanged')
    api('git/refs/heads/main',dict(sha=head,force=False),method='PATCH')
    if api('git/ref/heads/main')['object']['sha']!=head:
        raise RuntimeError('GitHub publication readback differs')
    git('update-ref','refs/remotes/origin/main',head,base)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--publish', action='store_true')
    parser.add_argument('--record', help='Exact version identity after a completed code change/build')
    parser.add_argument('--change', action='append', default=[])
    parser.add_argument('--status', choices=('implemented','built','installed'), default='implemented')
    parser.add_argument('--kind', choices=('server','client','launcher'), default='server')
    parser.add_argument('--receipt', type=Path, help='Required proof for an explicit installed record')
    args = parser.parse_args()
    if not Path('J:/Relocated/Temp').is_dir():
        raise RuntimeError('J: temporary storage is unavailable')
    for key in ('TEMP','TMP','TMPDIR'): os.environ[key]='J:/Relocated/Temp'
    os.environ['PYTHONDONTWRITEBYTECODE']='1'
    publication_error = None
    api_transport = False
    if args.publish:
        if git('branch','--show-current') != 'main':
            raise RuntimeError('Publication requires the dedicated catalog main checkout')
        try:
            git('pull', '--ff-only', 'origin', 'main')
        except subprocess.CalledProcessError as error:
            publication_error = error
            try:
                remote=api('git/ref/heads/main')['object']['sha']
                if (remote==git('rev-parse','refs/remotes/origin/main')
                        and git('merge-base',remote,'HEAD')==remote):
                    api_transport=True
                    publication_error=None
            except subprocess.CalledProcessError:
                pass  # Still update the local ledger when all networking is unavailable.
    path = REPO/'versions.json'
    if path.exists():
        releases = json.loads(path.read_text(encoding='utf-8'))
    else:
        releases = json.loads(REGISTRY.search((REPO/PAGE).read_text(encoding='utf-8'))[2])
        canonical = json.loads(REGISTRY.search((CANONICAL/PAGE).read_text(encoding='utf-8'))[2])
        known = {r['id'] for r in releases}
        for r in canonical:
            if r['id'] not in known:
                r.pop('source', None); r.pop('technical_log', None); releases.append(r)
    by_id = {r['id']:r for r in releases}
    # Older shortened server identities are matched before adding journal rows.
    for row in journal_rows():
        prior = row['id']
        # A local installation and a production installation can share a
        # commit. Retain the curated event for this exact date and time.
        if row['kind'] in ('server', 'launcher'):
            prefix = row['id'].split('-')[1][:8]
            if any(old.get('kind') == row['kind'] and old.get('status') == 'installed'
                   and old.get('date') == row['date'] and old.get('time') == row['time']
                   and prefix in old['id'].split('-') and ' · ' in old.get('label', '')
                   for old in by_id.values()):
                continue
        if row['kind'] in ('server','launcher'):
            head = row['id'].split('-')[1]
            aliases=[]
            for key, old in list(by_id.items()):
                match = re.match(r'(server|launcher)-([a-f0-9]{8,40})(?:-|$)',key)
                if match and (head.startswith(match[2]) or match[2].startswith(head)):
                    if old.get('status') in ('built','implemented') and key != row['id']:
                        continue  # Preserve separately dated development and build records.
                    if match[1] == row['kind']:
                        aliases.append(key)
                    elif old.get('managed_by') == 'build-journal':
                        del by_id[key]
            if aliases:
                prior=aliases[0]
                for alias in aliases[1:]:
                    if not by_id[prior].get('source') and by_id[alias].get('source'):
                        by_id[prior]['source']=by_id[alias]['source']
                    del by_id[alias]
        elif row['kind']=='client':
            number=re.match(r'client-(\d+)',row['id'])[1]
            prior=next((key for key in by_id if (m:=re.match(r'client-?0*(\d+)(?:-|$)',key))
                        and int(m[1])==int(number)
                        and ('config' not in row['id'] or 'config' in key or 'f-binding' in key)),prior)
        if by_id.get(prior,{}).get('source'):
            row['source']=by_id[prior]['source']
        if row['items']==['Состав выпуска уточняется по журналу.'] and by_id.get(prior,{}).get('items'):
            row['items']=by_id[prior]['items']
        row['id'] = prior; by_id[prior] = row
    notes=json.loads((REPO/'version-notes.json').read_text(encoding='utf-8'))
    for key,note in notes.items():
        if note.get('date') and note.get('kind'):
            by_id.setdefault(key,dict(note,id=key))
    for row in by_id.values():
        if row.get('managed_by') != 'build-journal': continue
        note=next((value for key,value in notes.items() if (
            row['id'].startswith(key) if key.startswith(('server-','launcher-'))
            else row['id']==key or row['id'].startswith(key+'-'))),None)
        if note:
            row['items']=note['items']
            row['descriptions']={}
            if note.get('label'): row['label']=note['label']
    if args.record:
        if not args.change: parser.error('--record requires at least one --change')
        if not re.fullmatch(r'[a-zA-Z0-9._-]{1,80}', args.record): parser.error('Invalid version identity')
        if args.status == 'installed':
            if args.receipt is None: parser.error('--status installed requires --receipt')
            proof=json.loads(args.receipt.read_text(encoding='utf-8-sig'))
            if proof.get('installed') is not True: parser.error('Receipt does not confirm installation')
            if args.kind == 'server' and not str(proof.get('head','')).startswith(args.record):
                parser.error('Receipt version differs from --record')
        key = args.kind+'-'+args.record
        old = by_id.get(key, {})
        rank = {'implemented':0,'built':1,'installed':2}
        status = old.get('status',args.status)
        if rank.get(args.status,0)>rank.get(status,0): status=args.status
        stamp = datetime.now(MSK)
        if args.status == 'installed' and proof.get('installed_utc'):
            stamp=datetime.fromisoformat(proof['installed_utc'].replace('Z','+00:00')).astimezone(MSK)
        by_id[key] = dict(old, id=key, label={'server':'Сервер ','client':'Клиент ','launcher':'Лаунчер '}[args.kind]+args.record[:8], kind=args.kind, status=status,
                         date=stamp.strftime('%Y-%m-%d'),time=stamp.strftime('%H:%M'),
                         items=list(dict.fromkeys(old.get('items',[])+[clean(v) for v in args.change])))
    releases = sorted(by_id.values(),key=lambda r:(r.get('date',''),r.get('time',''),r['id']),reverse=True)
    update_page(CANONICAL,releases); update_page(REPO,releases)
    if args.publish:
        if publication_error is not None:
            raise RuntimeError('Versions updated locally; GitHub synchronization failed, publication withheld') from publication_error
        staged = set(git('diff','--cached','--name-only').splitlines())
        if staged-set(OWNED): raise RuntimeError('Unrelated staged changes; publication refused')
        git('add','--',*OWNED)
        if git('diff','--cached','--name-only'):
            env=dict(os.environ)
            stamp=datetime.now(timezone.utc).replace(microsecond=0).isoformat()
            env.update(GIT_AUTHOR_DATE=stamp,GIT_COMMITTER_DATE=stamp)
            git('commit','-m','Update Bless version history by date',env=env)
        head=git('rev-parse','HEAD')
        base=git('rev-parse','refs/remotes/origin/main')
        if head!=base:
            if git('merge-base',base,head)!=base:
                raise RuntimeError('Catalog history diverged; no automatic merge')
            if set(git('diff','--name-only',base,head).splitlines())-set(OWNED):
                raise RuntimeError('Unrelated unpublished commits; publication refused')
            if not api_transport:
                try: git('push','origin','HEAD:main')
                except subprocess.CalledProcessError: api_transport=True
            if api_transport:
                for commit in git('rev-list','--reverse',base+'..'+head).splitlines():
                    api_push(base,commit)
                    base=commit
            print('Published '+git('rev-parse','HEAD'))
        else: print('Version history is already current')
    print(json.dumps(dict(versions=len(releases),latest=releases[0]['label']),ensure_ascii=False))


if __name__ == '__main__':
    main()
