"""Classify IMT file artifacts; never commits or claims SQL persistence."""
import datetime
import hashlib
import json
from pathlib import Path

PROJECT_ROOT = Path.home() / 'ChatGPT'
IMT_AREAS = ('Mapping', 'Market', 'Knowledge', 'Project IMT', '2.0')

def in_imt(path):
    p = Path(path).resolve()
    return any(p.is_relative_to(PROJECT_ROOT / area) for area in IMT_AREAS)

def is_imt(mode, source, target, cwd=None):
    detected = any(in_imt(p) for p in (source, target, cwd or Path.cwd()))
    if mode == 'generic' and detected:
        raise ValueError('IMT路径不能用generic绕过项目产物契约')
    return mode == 'imt' or detected

def serialize(result):
    return result if isinstance(result, str) else json.dumps(result, ensure_ascii=False, indent=2)

def write_result(result, data, source, target, action, imt):
    dest = Path(target)
    if dest.resolve() == Path(source).resolve():
        raise ValueError('输出不可覆盖输入')
    if not imt:
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(serialize(result), encoding='utf-8')
        return {'ok': True, 'action': action, 'out': str(dest), 'database_saved': False, 'status': 'offline_file_generated'}
    # SQL provenance is an evidence reference, not permission or proof of adoption.
    input_hash = hashlib.sha256(Path(source).read_bytes()).hexdigest()
    clean = dict(result) if isinstance(result, dict) else result
    if isinstance(clean, dict):
        clean.pop('_artifact', None)
    content_hash = hashlib.sha256(serialize(clean).encode()).hexdigest()
    artifact_id = hashlib.sha256((action + ':' + input_hash + ':' + content_hash).encode()).hexdigest()
    if dest.exists():
        old = dest.read_text(encoding='utf-8')
        if isinstance(clean, dict):
            try:
                previous = json.loads(old)
                meta = previous.pop('_artifact', {})
                intact = previous == clean and meta.get('artifact_id') == artifact_id and meta.get('database_saved') is False
            except (ValueError, AttributeError):
                intact = False
        else:
            # Exact body and machine marker must both survive; no trust in ID alone.
            marker = '\n<!-- IMT-FILE-CONTRACT '
            original, sep, suffix = old.rpartition(marker)
            try:
                meta_text, ending = suffix.split(' -->\n', 1)
                meta = json.loads(meta_text)
                intact = bool(sep) and original == clean and ending == html_notice() and meta.get('artifact_id') == artifact_id and meta.get('database_saved') is False
            except (ValueError, AttributeError):
                intact = False
        if not intact:
            raise ValueError('同名产物已有不同内容；保留原件，使用新交付路径，不伪造SQL版本')
        return {'ok': True, 'action': action, 'out': str(dest), 'database_saved': False, 'status': 'existing_artifact_reused', 'artifact_id': artifact_id}
    meta = {'schema': 'imt-file-artifact/1.0', 'artifact_id': artifact_id, 'kind': 'read_only_export' if isinstance(clean, str) else 'uncommitted_proposal', 'purpose': action, 'database_saved': False, 'input_sha256': input_hash, 'generated_at': datetime.datetime.now(datetime.timezone.utc).isoformat(), 'sql_provenance': data.get('sql_provenance'), 'provenance_verified_by_this_script': False, 'requires_owner_commit_and_readback': True}
    if isinstance(clean, dict):
        clean['_artifact'] = meta
        text = serialize(clean)
    else:
        marker = json.dumps(meta, ensure_ascii=False).replace('<', '\\u003c').replace('>', '\\u003e')
        text = clean + '\n<!-- IMT-FILE-CONTRACT ' + marker + ' -->\n' + html_notice()
    dest.parent.mkdir(parents=True, exist_ok=True)
    # Exclusive create avoids accidental replacement of another owner's artifact.
    with dest.open('x', encoding='utf-8') as f:
        f.write(text)
    return {'ok': True, 'action': action, 'out': str(dest), 'database_saved': False, 'status': meta['kind'], 'artifact_id': artifact_id}

def html_notice():
    return '<aside role="note">只读文件展示；不是数据库保存回执。未采用的变更须由原负责人经 SQL 提交并读回。</aside>'
