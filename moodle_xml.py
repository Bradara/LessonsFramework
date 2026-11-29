#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Генерира банка с въпроси във формат Moodle XML от JSON спецификация.

Употреба:
    python moodle_xml.py "Lessons/IT/8 клас/moodle/<урок>.json"            -> <урок>.xml до JSON-а
    python moodle_xml.py spec.json -o out.xml
    python moodle_xml.py --all                                              -> всички Lessons/**/moodle/*.json

Формат на спецификацията (виж README, раздел "Moodle XML банки с въпроси"):
{
  "category": "ИТ 8 клас/Урок 6 – Периферни устройства",   # основна категория (под $course$/top)
  "prefix": "У6",                                           # представка в имената на въпросите
  "groups": [
    {"category": "1. Схема", "questions": [ {"type": "...", ...}, ... ]}
  ]
}

Поддържани типове (всички са стандартни в Moodle, освен "ordering").
ВНИМАНИЕ: в XML типът за съпоставяне е type="matching" (не "match").
"Плъзгане на думи в текст" (ddwtos) и "Есе" (essay) нарочно НЕ се поддържат – вместо тях gapselect,
matching, shortanswer или multichoice (въпросите трябва да се оценяват автоматично).

  multichoice  text, answers[], correct (индекс или списък индекси), feedback[] (по избор)
  truefalse    text, answer (true/false), feedback (обяснение – показва се при грешен отговор)
  matching     text, pairs [[въпрос, отговор], ...], distractors [] (по избор)
  gapselect    text с [[1]], [[2]]...; options[] – options[i] е верният отговор за [[i+1]];
               extra[] – допълнителни грешни опции (по избор)
  shortanswer  text, answers [] (всички приети), casesensitive (по избор)
  numerical    text, answer, tolerance (по избор), unit (по избор)
  ordering     text, items[] в правилния ред  (qtype_ordering – стандартен от Moodle 4.4,
               в по-стари версии е допълнителен плъгин)
Общи полета: name, generalfeedback, grade (по подразбиране 1), penalty.
"""

import argparse
import json
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent


def cdata(html: str) -> str:
    return '<![CDATA[' + str(html).replace(']]>', ']]]]><![CDATA[>') + ']]>'


def text_el(tag: str, value: str, fmt: str = 'html', attrs: str = '') -> str:
    """<tag format="html"><text><![CDATA[...]]></text></tag>"""
    fmt_attr = f' format="{fmt}"' if fmt else ''
    return f'<{tag}{fmt_attr}{attrs}><text>{cdata(value)}</text></{tag}>'


def plain(value: str) -> str:
    return f'<text>{escape(str(value))}</text>'


def p(html: str) -> str:
    """Обвива текста в <p>, ако вече не е HTML."""
    s = str(html).strip()
    return s if s.startswith('<') else f'<p>{s}</p>'


COMBINED_FB = (
    text_el('correctfeedback', '<p>Вашият отговор е верен.</p>')
    + text_el('partiallycorrectfeedback', '<p>Вашият отговор е частично верен.</p>')
    + text_el('incorrectfeedback', '<p>Вашият отговор е грешен.</p>')
    + '<shownumcorrect/>'
)


def header(q: dict, qtype: str, name: str, default_penalty: str) -> str:
    return (
        f'<question type="{qtype}">'
        f'<name>{plain(name)}</name>'
        + text_el('questiontext', p(q['text']))
        + text_el('generalfeedback', p(q['generalfeedback']) if q.get('generalfeedback') else '')
        + f'<defaultgrade>{q.get("grade", 1)}</defaultgrade>'
        + f'<penalty>{q.get("penalty", default_penalty)}</penalty>'
        + '<hidden>0</hidden>'
    )


def q_multichoice(q, name):
    correct = q['correct'] if isinstance(q['correct'], list) else [q['correct']]
    single = len(correct) == 1
    fbs = q.get('feedback') or [''] * len(q['answers'])
    out = header(q, 'multichoice', name, '0.3333333')
    out += f'<single>{"true" if single else "false"}</single>'
    out += f'<shuffleanswers>{"true" if q.get("shuffle", True) else "false"}</shuffleanswers>'
    out += '<answernumbering>abc</answernumbering><showstandardinstruction>0</showstandardinstruction>'
    out += COMBINED_FB
    wrong = len(q['answers']) - len(correct)
    for i, a in enumerate(q['answers']):
        if i in correct:
            frac = '100' if single else f'{100 / len(correct):.5f}'.rstrip('0').rstrip('.')
        else:
            frac = '0' if single else f'-{100 / max(wrong, 1):.5f}'.rstrip('0').rstrip('.')
        out += (f'<answer fraction="{frac}" format="html"><text>{cdata(a)}</text>'
                + text_el('feedback', fbs[i] if i < len(fbs) else '') + '</answer>')
    return out + '</question>'


def q_truefalse(q, name):
    fb = q.get('feedback', '')
    right, wrong = ('true', 'false') if q['answer'] else ('false', 'true')
    out = header(q, 'truefalse', name, '1')
    out += (f'<answer fraction="100" format="moodle_auto_format"><text>{right}</text>'
            + text_el('feedback', '<p>Вярно.</p>') + '</answer>')
    out += (f'<answer fraction="0" format="moodle_auto_format"><text>{wrong}</text>'
            + text_el('feedback', p(fb) if fb else '') + '</answer>')
    return out + '</question>'


def q_matching(q, name):
    out = header(q, 'matching', name, '0.3333333')
    out += '<shuffleanswers>true</shuffleanswers>' + COMBINED_FB
    for sub, ans in q['pairs']:
        # подвъпросите са обикновен текст – екранираме, за да не изчезне напр. "cd <име на папка>"
        out += text_el('subquestion', p(escape(sub))).replace('</subquestion>', f'<answer>{plain(ans)}</answer></subquestion>')
    for d in q.get('distractors', []):
        out += f'<subquestion format="html"><text></text><answer>{plain(d)}</answer></subquestion>'
    return out + '</question>'


def _gaps(q, qtype, tag):
    opts = list(q['options'])
    n = len(opts)
    for i in range(1, n + 1):
        if f'[[{i}]]' not in q['text']:
            raise ValueError(f'{qtype}: липсва [[{i}]] в текста на "{q.get("name", q["text"][:40])}"')
    out = header(q, qtype, q['_name'], '0.3333333')
    out += f'<shuffleanswers>{"1" if q.get("shuffle", True) else "0"}</shuffleanswers>' + COMBINED_FB
    for o in opts + list(q.get('extra', [])):
        inner = plain(o) + '<group>1</group>'
        out += f'<{tag}>{inner}</{tag}>'
    return out + '</question>'


def q_gapselect(q, name):
    q = dict(q, _name=name)
    return _gaps(q, 'gapselect', 'selectoption')



def q_shortanswer(q, name):
    out = header(q, 'shortanswer', name, '0.3333333')
    out += f'<usecase>{1 if q.get("casesensitive") else 0}</usecase>'
    for a in q['answers']:
        out += f'<answer fraction="100" format="moodle_auto_format">{plain(a)}' + text_el('feedback', '') + '</answer>'
    return out + '</question>'


def q_numerical(q, name):
    out = header(q, 'numerical', name, '0.3333333')
    out += (f'<answer fraction="100" format="moodle_auto_format">{plain(q["answer"])}'
            + text_el('feedback', '') + f'<tolerance>{q.get("tolerance", 0)}</tolerance></answer>')
    if q.get('unit'):
        out += f'<units><unit><multiplier>1</multiplier><unit_name>{escape(q["unit"])}</unit_name></unit></units>'
        out += '<unitgradingtype>0</unitgradingtype><unitpenalty>0.1</unitpenalty><showunits>3</showunits><unitsleft>0</unitsleft>'
    return out + '</question>'


def q_ordering(q, name):
    out = header(q, 'ordering', name, '0.3333333')
    out += ('<layouttype>VERTICAL</layouttype><selecttype>ALL</selecttype><selectcount>0</selectcount>'
            '<gradingtype>ABSOLUTE_POSITION</gradingtype><showgrading>SHOW</showgrading>'
            '<numberingstyle>123</numberingstyle>' + COMBINED_FB)
    for i, item in enumerate(q['items'], 1):
        out += f'<answer fraction="{i}.0000000" format="html"><text>{cdata(item)}</text></answer>'
    return out + '</question>'



BUILDERS = {
    'multichoice': q_multichoice, 'truefalse': q_truefalse, 'matching': q_matching,
    'gapselect': q_gapselect, 'shortanswer': q_shortanswer,
    'numerical': q_numerical, 'ordering': q_ordering,
}


def category(path: str) -> str:
    return f'<question type="category"><category>{plain("$course$/top/" + path)}</category></question>'


def build(spec: dict) -> tuple:
    parts = ['<?xml version="1.0" encoding="UTF-8"?>', '<quiz>']
    base = spec['category'].strip('/')
    prefix = spec.get('prefix', '')
    n = 0
    counts = {}
    for g in spec['groups']:
        if '/' in g.get('category', ''):
            raise ValueError(f'"/" в името на група създава подкатегория в Moodle: {g["category"]}')
        parts.append(category(base + '/' + g['category'] if g.get('category') else base))
        for q in g['questions']:
            n += 1
            qt = q['type']
            if qt not in BUILDERS:
                raise ValueError(f'Непознат тип въпрос: {qt}' + (' (ddwtos/essay не се ползват – замени с gapselect, matching, shortanswer или multichoice)' if qt in ('ddwtos', 'essay') else ''))
            short = q.get('name') or ' '.join(str(q['text']).split())[:60]
            name = f'{prefix}-{n:02d} {short}' if prefix else f'{n:02d} {short}'
            parts.append(BUILDERS[qt](q, name))
            counts[qt] = counts.get(qt, 0) + 1
    parts.append('</quiz>')
    xml = '\n'.join(parts) + '\n'
    ET.fromstring(xml.encode('utf-8'))  # проверка за добре формиран XML
    return xml, n, counts


def convert(spec_path: Path, out_path: Path = None) -> None:
    spec = json.loads(spec_path.read_text(encoding='utf-8'))
    xml, n, counts = build(spec)
    out_path = out_path or spec_path.with_suffix('.xml')
    out_path.write_text(xml, encoding='utf-8', newline='\n')
    summary = ', '.join(f'{k}: {v}' for k, v in sorted(counts.items()))
    print(f'✅ {out_path.relative_to(ROOT) if out_path.is_relative_to(ROOT) else out_path} – {n} въпроса ({summary})')


def main():
    ap = argparse.ArgumentParser(description='JSON спецификация -> Moodle XML банка с въпроси')
    ap.add_argument('spec', nargs='?', help='път до .json спецификация')
    ap.add_argument('-o', '--output', help='изходен .xml файл (по подразбиране – до JSON-а)')
    ap.add_argument('--all', action='store_true', help='обработва всички Lessons/**/moodle/*.json')
    a = ap.parse_args()
    if a.all:
        specs = sorted((ROOT / 'Lessons').rglob('moodle/*.json'))
        if not specs:
            print('Няма намерени Lessons/**/moodle/*.json')
        for s in specs:
            convert(s)
    elif a.spec:
        convert(Path(a.spec).resolve(), Path(a.output).resolve() if a.output else None)
    else:
        ap.print_help()
        sys.exit(1)


if __name__ == '__main__':
    main()
