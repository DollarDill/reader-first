"""Scan checks for documents written to the writing standard.

Usage: python3 scan_check.py [--publish] <file.md> [<file.md> ...]
       python3 scan_check.py [--publish] --document <first.md> ... <last.md>
       python3 scan_check.py [--publish] --document --no-references <first.md> ... <last.md>
       python3 scan_check.py --page "<type>" <file.md> [<file.md> ...]
Reports broken relative links, broken in-page anchors, banned words outside code and quotes, bold past the
one phrase that a section can hold, British
spellings outside code and quotes (the standard uses US English), lists over 7 items, the References list,
and the first line under each heading. It reports the
writer's voice, names and gendered pronouns, a section or code cited as plain text, an acronym with no
expansion, a body section with no number, a missing Contents list, a missing takeaway, and a header line with no project. It reports a file
over 60 KiB, where VS Code drops its figures. In a research document with an
EV- entry, it reports each sentence that states a count and does not link the entry. A research page and
its proof file are tested against standard 9.2. It prints the
words before the Appendix, and when the title names a type ("# <Subject>: Decision doc"), compares them with
that type's length limit in the rules.md section 9 table.
The settings turn off a style check by the name that starts it, such as "checks-off: spelling, word"
(settings.py). The links, the references, the citations, the counts, --publish and the task IDs always run, and so does
the test for a research finding with no confidence or no evidence.
With --document, the files are one document in reading order, such as a design split into one file per
section, and the References test and the length count run across all of them.
With --publish, each relative link is reported, as a reader of the published page cannot open it.
With --page, each file is a page in the docs of a codebase, such as a README, and has the page form of standard 9.13:
its first figure sits above its first section, and an owner line, a Contents list, a section number, a takeaway
callout, a figure heading or a References section is a fault. <type> is a name in the rules.md section 9 table.

--review prints each file and the questions. It takes --type "<type>" and --terms "<a>; <b>".
"""
import os
import re
import sys
from urllib.parse import unquote

# Standard 5.1: VS Code's Markdown Editor opens a file over 64 KiB (65,536 bytes) as raw text. The check leaves
# room for a later edit.
MAX_KIB = 60
BANNED = re.compile(
    r"—|–|…|;|\bshould\b|\bmay\b|\bmight\b|\bcould\b|has been|"
    r"\b[Cc]heck(s|ed|ing)?\b|\bverify\b|\b(don|isn|can|won|doesn|it)'[a-z]+"
)
# Standard 5.5: bold that starts a line, after a quote, list or task mark, is a label. Bold from the end of
# one sentence to the end of the next is a whole sentence.
BOLD_START = re.compile(r"\s*(?:> ?)*(?:(?:[-*+]|\d+[.)]) (?:\[[ xX]\] )?)?\*\*")
BOLD_SENTENCE = re.compile(r"[.!?] \*\*[^*]+(?:[.!?]\*\*|\*\*[.!?])(?=\s|$)")
REFS_HEADING = re.compile(r"^(#{1,2}) (?:\d+ )?References\s*$")
LINK = re.compile(r"(?<!!)\[[^\]]*\]\((<[^>]+>|[^)\s]+)\)")
CODE_SPAN = re.compile(r"`[^`]*`")
FIGURE_HEADING = re.compile(r"^(#{2,6}) Figure \d+[a-z]?: ")
# Standard 5.1: the header line. Older documents start it with the owner.
HEADER_LINE = re.compile(r"(?!\|)(?:[^|]*\|)*\s*\**Owner\**:")
NAMES_PROJECT = re.compile(r"\**Project\**:\** +[^|<\s*][^|]*\| ")
HEADER_FIELD = re.compile(r"\s*\**(?:Project|Owner|Date|Written|Review by|Decide by|Status|Reader)\**:")


def is_header(line):
    """A line with an Owner field, or with two known fields, in any order."""
    return bool(HEADER_LINE.match(line)) or not line.startswith("|") and sum(
        bool(HEADER_FIELD.match(field)) for field in line.split("|")) > 1



# The style checks that the settings turn off, by the name that starts each finding
OFF = set()
NO_LEAD = []    # each page of a codebase that lacks its lead figure


def report(finding, always=False):
    """Print a finding, unless the settings turn its check off. always: it is about a source, so it stays."""
    if always or re.match(r"  (task ID|[a-z]+)", finding).group(1) not in OFF:
        print(finding)


def turn_off(path, say=True):
    """Take the style checks that are off from the settings for this document's folder."""
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    try:
        from settings import checks_off
    except ImportError:
        return
    names, source, faults = checks_off(os.path.dirname(os.path.abspath(path)), os.environ)
    OFF.clear()
    OFF.update(names)
    if say:
        for fault in faults:
            print(f"  settings: {fault}")
        if names:
            where = "the project's" if source == "project" else "your"
            print(f"  off: {', '.join(names)}, in {where} settings")


def link_target(target):
    """A link target as a path: the angle brackets of `<a b.md>` dropped, and `%20` and the like decoded."""
    if target.startswith("<") and target.endswith(">"):
        target = target[1:-1]
    return target if target.startswith("http") else unquote(target)
CONTENTS_ITEM = re.compile(r"^\s*- \[[^\]]+\]\(#[^)]+\)\s*$")
IZE_STEMS = ("organi|recogni|priori|summari|emphasi|minimi|maximi|optimi|reali|utili|standardi|capitali|categori|"
             "authori|customi|finali|initiali|normali|visuali|synchroni|speciali|characteri|seriali|saniti|memori|"
             "critici|apologi|itemi|locali|generali|centrali|formali|moderni|harmoni|scrutini|stabili|digiti|randomi|"
             "parameteri|tokeni|containeri")
BRITISH = re.compile(
    r"\b(colours?|coloured|behaviours?|favour\w*|honour\w*|labour\w*|neighbour\w*|licences?|catalogues?|centres?|"
    r"metres?|programmes?|judgement|artefacts?|travell(?:ed|ing)|cancell(?:ed|ing)|modell(?:ed|ing)|labell(?:ed|ing)|"
    r"signalling|levelled|defence|offence|grey|whilst|amongst|analys(?:e|ed|ing)|"
    rf"(?:{IZE_STEMS})s(?:e|ed|es|ing|ation|ations))\b", re.I)


def contents_lines(lines):
    """Line numbers of the Contents list (standard 5.1): the 'Contents:' line and the linked items under it.
    The list is navigation, so the 7-item limit for lists skips it."""
    label = next((i for i, l in enumerate(lines) if l.strip() == "Contents:"), None)
    if label is None:
        return set()
    out, i = {label + 1}, label + 1
    while i < len(lines) and (not lines[i].strip() or CONTENTS_ITEM.match(lines[i])):
        if lines[i].strip():
            out.add(i + 1)
        i += 1
    return out


# Standard 4.1 and 4.2: each pattern is a fault that the owner's notes flagged more than once.
VOICE = [
    (re.compile(r"\bbecause\b", re.I), "because: give a cause as a condition and its result (standard 4.2)"),
    (re.compile(r"\b(we ask|we propose|our proposal|this document|this section)\b", re.I),
     "narration: state the fact, not the document (standard 4.2)"),
    (re.compile(r"\b(your \[?(\w+ )?(comment|review|note|feedback)|raised by)\b", re.I),
     "attribution: state the concern as a fact (standard 4.2)"),
    (re.compile(r"\b(clearly|obviously)\b", re.I),
     "view word: state the fact, and let the reader judge it (standard 4.2)"),
    (re.compile(r"\bby hand\b", re.I), "by hand: say who does the work, and never this for work done together (standard 4.2)"),
]
PRONOUN = re.compile(r"\b(he|she|him|her|his|hers|himself|herself)\b", re.I)
# Standard 4.1: name the role. An initial and a surname marks a person.
PERSON = re.compile(r"\b[A-Z]\. ([A-Z][a-z]+)\b")
# A word that starts a sentence, not a surname: "from I to J. Each task" names no one.
NOT_SURNAMES = set("""
A An And All Also After As At Before Both But Each Every For From Here If In It Its No On One Only Or Our So
Some That The Then There These They This Those To Two Three We When With You Your
""".split())
SECTION_CITE = re.compile(r"\bsections? \d+(\.\d+)*\b|\([A-Z][\w-]* v\d+\)", re.I)
CODE = re.compile(r"\b[A-Z]{1,3}-\d{2}\b")
# Standard 6.5: letters on parts and numbers on flows replace the component and flow codes.
RETIRED_CODE = re.compile(r"\b(?:C|NF)-\d{2}\b")
ACRONYM = re.compile(r"\b[A-Z]{2,6}s?\b(?!-\d)")
NO_EXPANSION_NEEDED = set("""
API URL HTTP HTTPS JSON YAML CSV PNG SVG PDF HTML CSS XML UTC ID OK AWS GCP IAM SQL CLI PR UI SDK DNS TLS SSL
SSO CPU RAM GB MB KB TB CI CD AI IP TCP UDP SSH VM OS FAQ IBM NIST OWASP ISO IEC IEEE ICD BPMN ASCII RFC BCP
WCAG APA REST MCP GKE UK US GOV ARID DRY SG CP STRIDE DRAFT FINAL RETIRED IN REVIEW HIGH MEDIUM LOW IMPORTANT
NOTE TIP WARNING CAUTION PROPOSED AGREED MUST SHOULD MAY NOT UNRESOLVED LEAD SOURCE OF TRUTH PROJECTION SUMMARY
MIT FIRST ALSO CAN WRITE READ ONLY DONE PARTLY OPEN NEW NONE README AGENTS YYYY MM DD MET YES NO UNDER REVIEW
ENDORSED RESOLVED CRITICAL EXISTING STARTED APPLICABLE PREFERRED PARTIALLY N/A
""".split())


def slug(h):
    return re.sub(r"[^a-z0-9 -]", "", h.lower()).strip().replace(" ", "-")


def heading_slugs(text):
    """Anchors that a heading can have: the GitHub form, and the form some renderers use, which turns "3.4" into "3-4"."""
    heads = re.findall(r"^#{1,6} (.+)$", text, re.M)
    return {slug(h) for h in heads} | {re.sub(r"[^a-z0-9]+", "-", h.lower()).strip("-") for h in heads}


def strip_quoted(line):
    line = re.sub(r"`[^`]*`", "", line)
    line = re.sub(r'"[^"]*"', "", line)
    line = re.sub(r"&#?\w+;", "", line)
    return line


def sources(path, lines, document_files):
    """Each source that the lines link, once, in order: a web URL or a file outside this document, without its anchor."""
    found, in_code = [], False
    for line in lines:
        if line.startswith("```"):
            in_code = not in_code
            continue
        if in_code:
            continue
        for target in LINK.findall(re.sub(r"`[^`]*`", "", line)):
            base = link_target(target).split("#")[0]
            if not base or (re.match(r"^[a-z][a-z0-9+.-]*:", base) and not base.startswith("http")):
                continue
            if not base.startswith("http"):
                base = os.path.normpath(os.path.join(os.path.dirname(path), base))
            if base in document_files:
                continue
            if base not in found:
                found.append(base)
    return found


def check_references(parts, label):
    """parts: [(path, lines)] in reading order. The References heading must open the last section."""
    document_files = {os.path.normpath(p) for p, _ in parts}
    body, refs, heading_at = [], [], None
    for i, (path, lines) in enumerate(parts):
        for n, line in enumerate(lines):
            m = REFS_HEADING.match(line)
            if m:
                heading_at = (i, n, len(m.group(1)))
    if heading_at is None:
        cited = [s for p, ls in parts for s in sources(p, ls, document_files)]
        report(f"  references: {label} has no References section, and the text links {len(set(cited))} sources")
        return
    i, n, level = heading_at
    later = [l for l in parts[i][1][n + 1:] if re.match(rf"^#{{1,{level}}} ", l)] + \
        [l for _, ls in parts[i + 1:] for l in ls if re.match(r"^#{1,2} ", l)]
    if later:
        report(f"  references: References is not the last section, {later[0][:60]!r} follows it")
    for path, lines in parts[:i] + [(parts[i][0], parts[i][1][:n])]:
        body += [s for s in sources(path, lines, document_files) if s not in body]
    ref_lines = parts[i][1][n + 1:]
    listed, twice = [], []
    for line in ref_lines:
        for s in sources(parts[i][0], [line], document_files):
            (twice if s in listed else listed).append(s)
    missing = [s for s in body if s not in listed]
    report(f"  references: {len(body)} sources linked in the text, {len(listed)} listed, "
           f"{len(missing)} missing, {len(twice)} listed twice")
    for s in missing:
        print(f"    missing: {s}")
    for s in twice:
        print(f"    twice: {s}")


def prose_lines(lines):
    """Yield (line number, cells) for each line of prose before References, outside code.

    A table row yields its cells, and a table cell under an "Owner" header or in the first column yields
    as owner=True or first=True, so that a test can skip a cell that names or defines on purpose.
    """
    in_code, header = False, None
    for n, line in enumerate(lines, 1):
        if line.startswith("```"):
            in_code = not in_code
            continue
        if in_code:
            continue
        if is_header(line):
            yield n, line, {"owner": True, "first": False}
            continue
        if REFS_HEADING.match(line):
            return
        if line.startswith("|"):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if all(re.fullmatch(r":?-+:?", c) for c in cells if c):
                continue
            if header is None:
                header = cells
                continue
            for i, cell in enumerate(cells):
                col = header[i] if i < len(header) else ""
                yield n, cell, {"owner": col in ("Owner", "Who"), "first": i == 0}
            continue
        header = None
        yield n, line, {"owner": False, "first": False}


def unlinked(text):
    """The text with code spans, quotes and every markdown link removed."""
    text = re.sub(r"`[^`]*`", "", text)
    text = re.sub(r"!?\[[^\]]*\]\([^)]*\)", "", text)
    return re.sub(r'"[^"]*"', "", text)


# With --document, the text of every file in the set: an acronym expanded in any file counts as expanded.
POOLED_TEXT = None
# The research type, when --type names it: a page whose title names no type still has its form.
DECLARED = None


def check_repeated_faults(path, lines, text, page=False):
    """Standard 4.1, 4.2, 6.2 and 6.5: the faults that drew repeated owner notes. On a page, the first column of a
    table names a figure's parts by letter, as in "A. Developer", so it names no person."""
    seen_acronyms = {}
    for n, cell, where in prose_lines(lines):
        plain = strip_quoted(cell)
        for pattern, rule in VOICE:
            hit = pattern.search(plain)
            if hit:
                report(f"  voice L{n}: {hit.group(0)!r}: {rule}")
        hit = PRONOUN.search(plain)
        if hit:
            report(f"  pronoun L{n}: {hit.group(0)!r}: use the role, or 'they' (standard 4.1)")
        if not where["owner"] and not cell.startswith("#") and not (page and where["first"]):
            hit = next((m for m in PERSON.finditer(plain) if m.group(1) not in NOT_SURNAMES), None)
            if hit:
                report(f"  name L{n}: {hit.group(0)!r}: name the role, not the person (standard 4.2)")
        bare = unlinked(cell)
        hit = SECTION_CITE.search(bare)
        if hit:
            report(f"  cite L{n}: {hit.group(0)!r} is plain text: link the heading (standard 6.2)")
        if not where["first"] and not cell.startswith("#"):
            for code in CODE.findall(bare):
                report(f"  code L{n}: {code!r} is not a link to its definition (standard 6.5)")
        for code in RETIRED_CODE.findall(CODE_SPAN.sub("", cell)):
            report(f"  code L{n}: {code!r}: letters on parts and numbers on flows replace this code (standard 6.5)")
        prose = strip_quoted(re.sub(r"\]\([^)]*\)|<?https?://\S+", "", re.sub(r"\]\([^)]*\)", "]", cell)))
        for word in BRITISH.findall(prose):
            report(f"  spelling L{n}: {word!r} is not US spelling (standard 4.1): {cell[:100]}")
        for word in ACRONYM.findall(prose):
            acronym = word[:-1] if word.endswith("s") and word[:-1].isupper() else word
            if acronym not in NO_EXPANSION_NEEDED:
                seen_acronyms.setdefault(acronym, n)
    for acronym, n in seen_acronyms.items():
        a = re.escape(acronym)
        defined = re.search(rf"\({a}s?\)|\({a}s? [^)]*\)|\b{a} \(|^\| {a} \||^{a}: |\b{a}, (the|a|an)\b",
                            POOLED_TEXT or text, re.M)
        if not defined:
            report(f"  acronym L{n}: {acronym!r} has no expansion in the document (standard 4.1)")


def repository_root(path):
    """The folder that holds .git, above this file, or None."""
    d = os.path.dirname(os.path.abspath(path))
    while not os.path.exists(os.path.join(d, ".git")):
        if d == os.path.dirname(d):
            return None
        d = os.path.dirname(d)
    return d


def check_publish(path, lines, page=False):
    """Standard 6.3: a published page links no local file, as its reader cannot open one. A page in a codebase's docs is
    published with its repository, so only a link that leaves the repository is a fault (standard 9.13)."""
    root = repository_root(path) if page else None
    for n, line in enumerate(lines, 1):
        shown = re.sub(r"`[^`]*`", "", line)
        for target in LINK.findall(shown) + [target for _, target in IMAGE.findall(shown)]:
            target = link_target(target)
            if root and os.path.commonpath([root, os.path.abspath(
                    os.path.join(os.path.dirname(path), target.split("#")[0]))]) == root:
                continue
            if not target.startswith(("http", "#", "mailto:")):
                report(f"  local L{n}: {target!r}: replace with a source that the reader can open (standard 6.3)")


CONFIDENCE = re.compile(r"^(HIGH|MEDIUM|LOW)\b")
APPENDIX_OR_REFS = re.compile(r"^## (Appendix\b|(\d+ )?References\s*$)")


# Standard 9.13: the parts of an internal document that a public page leaves out.
PAGE_FAULTS = [
    (HEADER_LINE, "an owner line: git holds who wrote it and when"),
    (re.compile(r"^(Contents:|#{2,6} (Table of )?[Cc]ontents\s*$)"), "a Contents list: GitHub and a docs site build their own"),
    (re.compile(r"^> \[!IMPORTANT\]"), "a takeaway callout: put the point in the first line under the heading"),
    (re.compile(r"^#{2,6} \d{1,2}(\.\d+)* [A-Z]"), "a section number: name the section by what it holds"),
    (FIGURE_HEADING, "a figure heading: the alt text and the line above the figure say what it shows"),
    (re.compile(r"^#{1,6} References:?\s*$"), "a References section: link each source where the text names it"),
]


# A fenced code block, which can sit indented in a list item, a code span, or a comment: the first to open wins.
CODE_OR_COMMENT = re.compile(r"^[ \t]*(?P<fence>`{3,}|~{3,})[^\n]*\n(?P<code>.*?)^[ \t]*(?P=fence)[ \t]*$"
                             r"|`[^`\n]+`|(?P<comment><!--.*?-->)", re.S | re.M)


# A number with a period opens a step on a page of steps, and a section anywhere else.
STEP_HEADING = re.compile(r"^#{2,6} \d{1,2}\. ")
STEP_PAGES = ("install page", "how-to guide")


def page_lines(text):
    """The lines of a page with its front matter, its comments and the content of each code block blank: a reader sees
    no comment, and no rule here reads code. Line numbers stay."""
    def newlines(part):
        return re.sub(r"[^\n]", "", part)

    def blank(m):
        if m.group("fence"):
            return "```\n" + newlines(m.group("code")) + "```"
        return newlines(m.group(0)) if m.group("comment") else m.group(0)
    text = re.sub(r"\A---\n.*?\n---(?=\n|\Z)", lambda m: newlines(m.group(0)), text, flags=re.S)
    return CODE_OR_COMMENT.sub(blank, text).splitlines()


def check_page(lines, name):
    """Standard 9.13: the page form of a codebase's docs. name: the page's type."""
    in_code = False
    for n, line in enumerate(lines, 1):
        if line.startswith("```"):
            in_code = not in_code
        elif not in_code:
            for pattern, fix in PAGE_FAULTS:
                if pattern.match(line):
                    report(f"  page L{n}: {fix} (standard 9.13)")
            if STEP_HEADING.match(line) and name.lower() not in STEP_PAGES:
                report(f"  page L{n}: a section number: name the section by what it holds (standard 9.13)")


def words_before_appendix(lines):
    """Standard 9: the words that a reader reads before the Appendix, without the title, header line, Contents list, code, link addresses, table rules and a decision doc's question map (section 0.5)."""
    contents = contents_lines(lines)
    out, in_code, in_map = [], False, False
    for n, line in enumerate(lines, 1):
        if line.startswith("```"):
            in_code = not in_code
            continue
        if not in_code and line.startswith("## "):
            in_map = line.startswith("## 0.5 ")  # a decision doc's question map does not count (standard 9)
        if in_code or in_map or n in contents or line.startswith("# ") or is_header(line) \
                or line.startswith("Contents:"):
            continue
        if APPENDIX_OR_REFS.match(line):
            break
        if re.match(r"^\|[\s:|-]+\|$", line):
            continue
        out.append(re.sub(r"\]\([^)]*\)", "]", line))
    return len([w for w in " ".join(out).split() if re.search(r"[A-Za-z0-9]", w)])


RULES = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "references", "rules.md")


def type_limits(rules_path=RULES, pages=True):
    """Standard 9: {type name in lower case: (type name, limits)}, read from the type table in rules.md.
    The limits are the numbers in the "Length, at most" cell: none is no limit, two are a small and a large one.
    pages=False leaves out the pages of a codebase's docs, whose titles never name their type (standard 9.13)."""
    try:
        with open(rules_path) as f:
            text = f.read()
    except OSError:
        return {}
    table = re.search(r"^## 9 .*?(?=^## |\Z)", text, re.M | re.S)
    out = {}
    for line in (table.group(0) if table else "").splitlines():
        m = re.match(r"^\| \[([^\]]+)\]\([^)]*\) \|.*\| ([^|]+) \|$", line)
        if m and (pages or "codebase-docs.md" not in line):
            out[m.group(1).lower()] = (m.group(1), [int(n.replace(",", "")) for n in re.findall(r"\d[\d,]*", m.group(2))])
    return out


def title_type(lines):
    """The (type name, limits) that the title names, as in "# <Subject>: Decision doc", or None."""
    in_code = False
    for line in lines:
        if line.startswith("```"):
            in_code = not in_code
        elif not in_code and line.startswith("# "):
            _, sep, tail = line.rpartition(": ")
            return type_limits(pages=False).get(tail.strip().lower()) if sep else None
    return None


def check_length(words, typed, page=False):
    """Standard 9: print the words before the Appendix, against the limit of the type that the title names."""
    line = f"  length: {words:,} words" + ("" if page else " before the Appendix")
    if typed:
        name, limits = typed
        a = "an" if name[0] in "AEIO" else "a"
        if not limits:
            line += f", no limit for {a} {name}"
        elif len(limits) == 1:
            line += (f", over the {limits[0]:,} for {a} {name}: cut it to the limit (standard 9)" if words > limits[0]
                     else f", within the {limits[0]:,} for {a} {name}")
        else:
            small, large = limits[:2]
            if words > large:
                line += f", over the {large:,} for a large project: split the problem (standard 9)"
            elif words > small:
                line += f", over the {small:,} for a small change, within the {large:,} for a large project (standard 9)"
            else:
                line += f", within the {small:,} for a small change"
    report(line)


def project_fault(lines):
    """The number of a header line that does not start with the project, or None."""
    found = next(((n, l) for n, l in enumerate(lines[:12], 1) if is_header(l)), None)
    return found[0] if found and not NAMES_PROJECT.match(found[1]) else None


def check_project(lines, typed):
    """Standard 5.1: the header line names the project first. A typed document has one, apart from a merge doc."""
    if typed and typed[0] == "Merge doc":
        return
    n = project_fault(lines)
    if n:
        report(f"  project L{n}: the header line does not start with the project: write "
               "\"Project: <name> | Owner: ...\" (standard 5.1)")
    elif typed and not any(is_header(l) for l in lines[:12]):
        report("  project: no header line under the title: write \"Project: <name> | Owner: ...\" (standard 5.1)")


def is_proof(path):
    """The file for agents beside a research page (standard 9.2)."""
    return path.endswith(".proof.md")


def check_research_page(path, lines):
    """Standard 9.2: one page of an answer, a figure and a table, and its proof file."""
    rows, table, in_code, figures = [], False, False, 0
    for n, line in enumerate(lines, 1):
        if line.startswith("```"):
            in_code = not in_code
        if in_code:
            continue
        figures += len(IMAGE.findall(CODE_SPAN.sub("", line)))
        if re.match(r"^#{2,6} ", line) and not FIGURE_HEADING.match(line):
            report(f"  research L{n}: {line[:50]!r} is a section: the page has none, so move it to the proof file (standard 9.2)")
        if line.startswith("> [!"):
            report(f"  research L{n}: a callout: the page has none (standard 9.2)")
        cells = [c.strip() for c in line.strip().strip("|").split("|")] if line.startswith("|") else []
        if not cells:
            table = False
        elif cells[-1].strip("*").lower() in ("source", "sources"):
            table = True
        elif table and not re.fullmatch(r":?-+:?", cells[0]):
            rows.append((n, cells))
    found = [(n, cells) for n, cells in rows if not cells[0].startswith("Open:")]
    if not found:
        report("  research: no table of findings, with Source as its last column (standard 9.2)")
    if len(found) > 7:
        report(f"  research: {len(found)} findings, over 7: split the question (standard 9.2)")
    if figures > 1:
        report(f"  research: {figures} figures: the page has one (standard 9.2)")
    for n, cells in rows:
        if (n, cells) in found:
            if not SOURCED.search(cells[-1]):
                report(f"  research L{n}: a finding links no source in its last cell (standard 9.2)", always=True)
        elif not cells[-1]:
            report(f"  research L{n}: an open point does not say what settles it (standard 9.2)")
    proof = path[:-len(".md")] + ".proof.md"
    name = os.path.basename(proof)
    if not os.path.exists(proof):
        report(f"  research: no {name} beside the page: it holds the confidence and the evidence, for agents (standard 9.2)")
    elif not re.search(r"^### ", prose(proof), re.M):
        report(f"  research: {name} holds no findings (standard 9.2)")


def check_research(lines, length_checked=False, proof=False):
    """Standard 9.2: the findings of a research document, in its proof file. An older one holds them itself."""
    sections = [(n, l) for n, l in enumerate(lines, 1) if re.match(r"^## ", l)]
    findings_at = next((n for n, l in sections if re.match(r"^## (\d+ )?Findings\b", l)), None)
    if findings_at is None:
        return
    contents_at = next((n for n, l in enumerate(lines, 1)
                        if l.strip() == "Contents:" or l.startswith("Contents: ")), findings_at)
    top = lines[:contents_at - 1]
    if not proof and not any(l.startswith("|") and "Finding" in l and "Confidence" in l for l in top):
        report("  research: no findings table in the main point, with Finding and Confidence columns "
               "(standard 9.2)")
    words = words_before_appendix(lines)
    if not length_checked and words > 750:
        report(f"  research: {words} words before the Appendix, over 750 (standard 9.2)")
    end = next((n for n, l in sections if n > findings_at), len(lines) + 1)
    heads = [n for n in range(findings_at + 1, end) if lines[n - 1].startswith("### ")]
    if len(heads) > 7:
        report(f"  research: {len(heads)} findings, over 7: split the question (standard 9.2)")
    for i, h in enumerate(heads):
        stop = heads[i + 1] if i + 1 < len(heads) else end
        body, in_code = [], False
        for n in range(h + 1, stop):
            line = lines[n - 1]
            if line.startswith("```"):
                in_code = not in_code
                continue
            if not in_code and line.strip() and line.strip() != "---":
                body.append((n, line))
        label = f"L{h} {lines[h - 1][4:50]!r}"
        has_confidence = bool(body) and CONFIDENCE.match(body[0][1])
        if not has_confidence:
            report(f"  research {label}: the first line gives no HIGH, MEDIUM or LOW confidence (standard 6.4)", always=True)
        why_at = 1 if has_confidence else 0
        has_why = len(body) > why_at and body[why_at][1].startswith("Why it matters:")
        if not has_why:
            report(f"  research {label}: the line after the confidence does not start \"Why it matters:\" "
                   "(standard 9.2)")
        bullets = 0
        for n, line in body[why_at + (1 if has_why else 0):]:
            if line.startswith("- "):
                bullets += 1
            elif not re.match(r"^(\s+\S|\||>|Figure \d+:)", line):
                report(f"  research L{n}: a paragraph in a finding: make each fact a bullet, or move the reasoning "
                       "to the Appendix (standard 9.2)")
        if not 2 <= bullets <= 5:
            report(f"  research {label}: {bullets} evidence bullets, not 2 to 5 (standard 9.2)", always=not bullets)
    impl = next((n for n, l in sections if re.match(r"^## (\d+ )?Implications\b", l)), None)
    if impl:
        stop = next((n for n, l in sections if n > impl), len(lines) + 1)
        for n in range(impl + 1, stop):
            hit = re.search(r"\brecommend\w*", strip_quoted(lines[n - 1]), re.I)
            if hit:
                report(f"  research L{n}: {hit.group(0)!r} in Implications: state what the findings change, and link "
                       "a decision doc for the choice (standard 9.2)")


# A count: digits or a number word that stands alone. A version, a date, a time, a year and a code are none.
COUNT = re.compile(
    r"(?<![\w.:/#,-])(?:\d{1,3}(?:,\d{3})+|\d+)(?![\w:/-]|[.,]\w)|\b(?:two|three|four|five|six|seven|eight|nine|ten|eleven|twelve)\b",
    re.I)
MONTHS = r"(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*"
NO_COUNT = re.compile(rf"\b\d{{1,2}} {MONTHS}\b(?: \d{{4}})?|\b{MONTHS} \d{{1,2}}\b(?:, \d{{4}})?|\b(?:19|20)\d\d\b"
                      r"|(?:\b[A-Z]{2,}\)?|\b(?:[Ss]ections?|[Pp]ages?|[Ff]igures?|[Ll]ines?|[Vv]ersions?|HTTP|returns?|status|error)) \d+\b"
                      r"|\b[Tt]wo (?:open )?(?:questions|explanations|readings|sources)\b")
EV_LINK = re.compile(r"\]\(#ev-\d+", re.I)


def counts_in(text):
    """The counts that a piece of prose states, outside code, quotes and link text."""
    text = re.sub(r"\[[^\]]*\]\([^)]*\)", " ", re.sub(r'"[^"]*"', " ", CODE_SPAN.sub(" ", text)))
    return COUNT.findall(NO_COUNT.sub(" ", text))


def check_counts(lines):
    """Standard 6.1 and 9.2: in a research document that has an EV- entry, each sentence that states a count links it."""
    if not any(re.match(r"^## (\d+ )?Findings\b", l) for l in lines) or not any(re.match(r"^#{2,4} EV-\d+", l) for l in lines):
        return
    end = next((n for n, l in enumerate(lines) if APPENDIX_OR_REFS.match(l)), len(lines))
    contents, in_code, heading = contents_lines(lines), False, None
    for n, line in enumerate(lines[:end] + ["## end"], 1):
        if line.startswith("```"):
            in_code = not in_code
        elif in_code:
            continue
        elif line.startswith("#"):
            if heading:
                report(f"  count L{heading[0]}: {heading[1]!r} in a finding's heading, and the finding links no EV- entry: link it "
                       "in the confidence line if the document counted it (standard 9.2)")
            found = counts_in(re.sub(r"^#+ (?:F\d+\. )?", "", line)) if re.match(r"^### F\d+\.", line) else []
            heading = (n, found[0]) if found else None
        elif EV_LINK.search(line) and heading:
            heading = None
        if line.startswith(("#", "|", "![", "```")) or is_header(line) or n in contents or CONFIDENCE.match(line):
            continue
        for sentence in re.split(r"(?<=[.!?])\s+", line):
            found = counts_in(re.sub(r"^\s*(?:[-*+>]|\d+\.) ", "", sentence))
            if found and not EV_LINK.search(sentence):
                report(f"  count L{n}: {found[0]!r} with no EV- link in its sentence: link the entry if the document counted it "
                       f"(standard 6.1): {sentence[:90]}")


# A code span that a reader can run: a known tool or a slash command with an argument, a script by its path, or any
# program with a flag. "python 3.9" is a version, "git repository" a thing, and a tool's name alone a name.
TOOLS = ("apt apt-get aws backlog bash brew bun cargo cat cd chmod claude codex copilot cp curl docker dotnet export gcloud "
         "gemini gh git go gradle helm kubectl make mkdir mv mvn node npm npx pip pip3 pipx pnpm podman pytest python python3 "
         "rm ruby sed sh source ssh sudo systemctl terraform uv uvx wget yarn zsh").split()
NOT_A_COMMAND = r"(?!\d|[<>=~!]+ ?\d|(?:sure|to|of) |(?:image|repositor(?:y|ie)|repo|script|target|file|version)s?`)"
COMMAND = re.compile(r"`(?:\$ )?(?:[A-Z_][A-Z0-9_]*=\S* )*(?:(?:%s) %s[^`]+|/[a-z][\w:-]* [^`]+|\.{1,2}/[^ `]*(?:\.sh| [^`]+)"
                     r"|[a-z./~][\w./~-]*(?: [^`]*)? --?[A-Za-z][^`]*)`" % ("|".join(map(re.escape, TOOLS)), NOT_A_COMMAND))


def check_commands(text):
    """Standard 5.5: a command in a table wraps, and has no copy button, so it goes in a code block."""
    for n, line in enumerate(page_lines(text), 1):
        if line.lstrip("> ").startswith("|"):
            for m in COMMAND.finditer(line):
                report(f"  command L{n}: {m.group(0)} is in a table: put it in a code block (standard 5.5)")


IMAGE = re.compile(r"!\[([^\]]*)\]\((<[^>]+>|[^)\s]+)\)")


def drawing_helper():
    """The drawio module of the draw-figure skill beside this one, or None when it is not there."""
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "draw-figure", "scripts"))
    try:
        import drawio
        return drawio
    except ImportError:
        return None


def holds_drawio(path):
    """An .svg that draw.io can open again: it holds the drawing's source. A docs site can need the plain name."""
    try:
        with open(path, errors="replace") as f:
            return "mxfile" in f.read()
    except OSError:
        return False


def check_figures(path, lines, typed, page=False):
    """Standard 5.1, 5.7 and 7: each figure is one .drawio.svg that meets the bar, under a "Figure N:" heading one
    level below its holder, with alt text and at most 5 notes. A typed document, bar a reference guide, has a lead
    figure: before its second numbered section, or anywhere for a decision doc. A page has no figure headings, its lead
    figure sits above its first section, and a badge is not a figure (standard 9.13). Returns the figures, for
    check_letters()."""
    helper, drawn = drawing_helper(), []
    d = os.path.dirname(path)
    in_code, holder, figure_level, images = False, 1, None, []
    sections = [n for n, l in enumerate(lines, 1) if re.match(r"^## \d+", l)]
    for n, line in enumerate(lines, 1):
        if line.startswith("```"):
            in_code = not in_code
            continue
        if in_code:
            continue
        head = re.match(r"^(#{1,6}) ", line)
        if head:
            fig = FIGURE_HEADING.match(line)
            if fig:
                if len(fig.group(1)) != holder + 1:
                    report(f"  figure L{n}: the heading is at level {len(fig.group(1))}, not {holder + 1}: "
                           f"one level below the heading that holds it (standard 5.7)")
            else:
                holder = len(head.group(1))
            continue
        for m in IMAGE.finditer(CODE_SPAN.sub("", line)):
            alt, target = m.group(1).strip(), link_target(m.group(2))
            if not (page and target.startswith("http")):
                images.append(n)
            prev = next((l for l in reversed(lines[:n - 1]) if l.strip()), "")
            if not page and not FIGURE_HEADING.match(prev):
                report(f"  figure L{n}: no \"Figure N:\" heading above the image (standard 5.7)")
            if not alt:
                report(f"  figure L{n}: the image has no alt text (standard 5.7)")
            if target.startswith("http"):
                continue
            local = os.path.join(d, target)
            if not target.endswith(".drawio.svg") and not (page and target.endswith(".svg") and holds_drawio(local)):
                report(f"  figure L{n}: {target!r} is not a .drawio.svg: draw it as one .drawio.svg (standard 7.7)")
                continue
            if helper and os.path.exists(local):
                try:
                    faults = helper.check(local)
                    svg = open(local, encoding="utf-8").read()
                    drawn.append((n, target, helper.letters(svg), helper.names(svg)))
                except Exception as e:
                    faults = [f"the drawing helper cannot read it: {e}"]
                    drawn.append(None)
                for fault in faults:
                    report(f"  figure L{n}: {target}: {fault}")
            notes, k = 0, n
            while k < len(lines) and not lines[k].strip():
                k += 1
            while k < len(lines) and lines[k].startswith("- "):
                notes, k = notes + 1, k + 1
            if notes > 5:
                report(f"  figure L{n}: {notes} notes under the figure, over 5 (standard 5.7)")
    if page:
        first = next((n for n, l in enumerate(lines, 1) if l.startswith("## ")), len(lines) + 1)
        if typed[0].lower() != "reference guide" and (not images or images[0] > first):
            report("  figure: no lead figure above the first section (standard 9.13)")
            NO_LEAD.append(path)
    elif typed and typed[0].lower() == "plan" and not images and opens_with_steps(lines, sections):
        pass    # a numbered list of the parts stands in for the figure of a small plan (figures.md 7.4)
    elif typed and typed[0].lower() not in ("reference guide", "handoff", "merge doc", "prd"):   # figures.md 7.4: none required
        if not images:
            report(f"  figure: a {typed[0]} has a lead figure, and this one has no figure (standard 5.1)")
        elif typed[0].lower() != "decision doc" and len(sections) > 1 and images[0] > sections[1]:
            report(f"  figure L{images[0]}: the first figure sits after section 2: put the lead figure under the "
                   f"main point (standard 5.1)")
    return drawn


# A letter that names a part, as in "(B)", "(B, 2)", "(A and B)", "B (2)" or "B sends 2 to C".
LETTER_CITES = [re.compile(r) for r in (
    r"(?P<before>[\w-]*)[ ,]*\((?P<a>[A-Z])(?:(?:, | and | to )(?P<b>[A-Z]))?(?=\)|, \d)",
    r"(?<![\w/'-])(?P<a>[A-Z])(?= \(\d+\))",
    r"(?<![\w/'-])(?P<a>[A-Z]) [a-z]+ \d+ to (?P<b>[A-Z])(?![\w/'-])")]
# The first cell of a row that names a part, as in "| B. Queue |". On a page of code docs, C1 is a part inside C.
LETTER_ROW, PAGE_ROW = re.compile(r"^\s*\| *(?P<a>[A-Z])\. "), re.compile(r"^\s*\| *(?P<a>[A-Z](?:\d+[a-z]?)?)\. ")


def uses_letter(text, letter):
    """True when the text names a part by its letter. "A" can be the article: it is a letter after a small word, as in
    "to A and", before a word and a number, as in "A sends 2", or when no small word follows it."""
    edge = rf"(?<![\w/'-]){re.escape(letter)}(?![\w/'-])"
    if letter not in "AI":
        return re.search(edge, text) is not None
    return re.search(rf"(?<=[a-z] ){edge}|{edge}(?! [a-z])|{edge}(?= [a-z]+ \d)", text) is not None


def cited_letters(line, page):
    """The letters in a line that name parts. A letter that marks an option, or that shortens the word before it, as in
    "Responsible (R)", names no part."""
    for m in filter(None, [(PAGE_ROW if page else LETTER_ROW).match(line)]):
        yield m.group("a")
    for pattern in LETTER_CITES:
        for m in pattern.finditer(line):
            found = m.groupdict()
            before = (found.get("before") or "").lower()
            if before in ("option", "options", "either", "or", "choice") or before[:1] == found["a"].lower():
                continue
            yield from filter(None, (found["a"], found.get("b")))


def check_letters(files):
    """Standard 6.5: a figure has letters only when the text uses them, and the text uses only letters that a figure
    has. The alt text does not count, as a reader who sees the figure does not see it. files: for each file of the
    document, (its text, its figures, whether it is a page). A figure is (line, file, letters, names), or None when
    the helper cannot read it."""
    body, figures = [], []
    for text, found, page in files:
        figures += found
        for n, line in enumerate(page_lines(text), 1):
            if not line.startswith("#"):
                line = re.sub(r"\]\([^)]*\)|<?https?://\S+", "]", CODE_SPAN.sub("", IMAGE.sub("", line)))
                body.append((n, line, page))
    text = "\n".join(line for _, line, _ in body)
    readable = [f for f in figures if f]
    for n, target, letters, _ in readable:
        if letters and not any(uses_letter(text, letter) for letter in letters):
            report(f"  figure L{n}: {target} has letters that the text does not use: draw it with letters=False "
                   f"(standard 6.5)")
    if not figures or len(readable) < len(figures):
        return
    known = {letter for _, _, letters, names in readable for letter in letters | names}
    for n, line, page in body:
        for letter in dict.fromkeys(cited_letters(line, page)):
            if letter not in known:
                report(f"  figure L{n}: the text names part {letter}, and no figure has that letter (standard 6.5)")


def opens_with_steps(lines, sections):
    """True when a numbered list stands before the second numbered section, outside code."""
    fenced = False
    for line in lines[:sections[1] - 1 if len(sections) > 1 else len(lines)]:
        if line.lstrip().startswith("```"):
            fenced = not fenced
        elif not fenced and re.match(r"\d+\. ", line):
            return True
    return False


def task_id_patterns(path):
    """The task ID patterns for this document: the project's when its settings file names some, or else the user's."""
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    try:
        import lookup
        import ways_of_working as w
    except ImportError:
        return []
    project = lookup.project_root(os.path.dirname(os.path.abspath(path))) / ".reader-first" / w.NAME
    found, chosen, patterns = [], None, []
    for chosen in (project if project.is_file() and not project.is_symlink() else None, w.settings_path()):
        patterns = w.task_id_patterns(chosen.read_text(errors="replace")) if chosen else []
        if patterns:
            break
    for pattern in patterns:
        try:
            found.append(re.compile(pattern))
        except re.error:
            report(f"  task ID: the pattern {pattern!r} in {chosen} is not a valid regular expression")
    return found


def check_task_ids(path, lines):
    """Standard 4.2: a page that a person reads names each item in plain words, never by a task ID."""
    patterns = task_id_patterns(path)
    in_code = False
    for n, line in enumerate(lines, 1):
        if line.startswith("```"):
            in_code = not in_code
            continue
        if in_code:
            continue
        for pattern in patterns:
            for hit in pattern.finditer(re.sub(r"\]\([^)]*\)", "]", line)):
                report(f"  task ID L{n}: {hit.group(0)!r}: name the item in plain words (standard 4.2)")


def check_document_form(lines):
    """Standard 5.1, 5.2 and 5.6: the takeaways, the section numbers and the Contents list of a document."""
    for n, line in enumerate(lines, 1):
        if re.match(r"^#{1,2} \d+(\.\d+)? ", line) and not re.match(r"^#{1,2} \d+ (Appendix|References)\b", line):
            nxt = next((l for l in lines[n:] if l.strip()), "")
            if not nxt.startswith("> [!IMPORTANT]"):
                report(f"  takeaway L{n}: no IMPORTANT callout under {line[:60]}")

    # Standard 5.1 and 5.2: every document numbers its body sections and lists them in a Contents list, one to a line.
    in_code, first_section = False, None
    for n, line in enumerate(lines, 1):
        if line.startswith("```"):
            in_code = not in_code
        elif not in_code and line.startswith("## ") and not FIGURE_HEADING.match(line):
            first_section = first_section or n
            if not re.match(r"^## (\d+(\.\d+)? |Appendix\b|References\b)", line):
                report(f"  number L{n}: a body section with no number: {line[:60]}")
    if first_section:
        head = lines[:first_section - 1]
        flat = next((n for n, l in enumerate(head, 1) if l.startswith("Contents: ") and "](#" in l), None)
        label = next((n for n, l in enumerate(head, 1) if l.strip() == "Contents:"), None)
        if flat:
            report(f"  contents L{flat}: the sections sit on one line; list one section to a line (standard 5.1)")
        elif not label:
            report("  contents: no Contents list above the first section")
        elif not CONTENTS_ITEM.match(next((l for l in head[label:] if l.strip()), "")):
            report(f"  contents L{label}: no linked sections under the Contents: line")


def check(path, references=True, length=True, page=None, letters=True):
    """Returns the file as check_letters() takes it, and runs that check unless letters is False. page: the (type name, limits) of a page in the docs of a codebase, or None for a document."""
    d = os.path.dirname(path)
    source = text = open(path).read()
    lines = page_lines(text) if page else text.splitlines()
    text = "\n".join(lines) if page else text
    slugs = heading_slugs(text)
    links = [link_target(t) for t in re.findall(r"\]\((<[^>]+>|[^)]+)\)",
                                                CODE_SPAN.sub("", re.sub(r"^```.*?^```", "", text, flags=re.S | re.M)))]
    bad_files = [l for l in links if not l.startswith(("http", "#")) and not re.match(r"^[a-z][a-z0-9+.-]*:", l)
                 and not os.path.exists(os.path.join(d, l.split("#")[0]))]
    bad_anchors = [l for l in links if l.startswith("#") and l[1:] not in slugs]
    for l in links:
        target, _, anchor = l.partition("#")
        if not anchor or not target or target.startswith("http") or not target.endswith(".md"):
            continue
        p = os.path.join(d, target)
        if os.path.exists(p) and anchor not in heading_slugs(open(p).read()):
            bad_anchors.append(l)
    print(f"== {path}: {len(text.split())} words, broken files {bad_files}, broken anchors {bad_anchors}")
    turn_off(path)
    size = os.path.getsize(path)
    if size > MAX_KIB * 1024:
        report(f"  size: {os.path.basename(path)} is {size:,} bytes, over {MAX_KIB} KiB: split it into linked files, as "
               "VS Code opens a file over 64 KiB as raw text, with no figures (standard 5.1)")
    typed = page or title_type(lines) or (None if is_proof(path) else DECLARED)
    if length:
        # A README's limit is set besides its tables (standard 9).
        counted = [l for l in lines if not l.lstrip().startswith("|")] if page and page[0] == "README" else lines
        check_length(words_before_appendix(counted), typed, page=page is not None)
    if page:
        check_page(lines, page[0])
    else:
        one_page = typed and typed[0] == "Research document" and not any(re.match(r"^## \d+ Findings\b", l) for l in lines)
        if references and not (one_page or typed and typed[0] == "Merge doc"):     # one screen, with no References (standard 9.2, 9.11)
            check_references([(path, lines)], path)
        if one_page:
            check_research_page(path, lines)
        elif typed and typed[0] == "Research document":
            report("  research: this is the older form. A new one is one page, with a proof file beside it (standard 9.2)")
            check_document_form(lines)
        elif not is_proof(path):
            check_document_form(lines)
        check_project(lines, typed or is_proof(path) and ("Proof", []))

    # A house template keeps its own emphasis (standard 9): the decision doc's problem statement is one bold
    # sentence, in a quote, as the first line under its "### Problem statement" heading.
    in_code, after_problem, bold_marks = False, False, 0
    for n, line in enumerate(lines, 1):
        if line.startswith("```"):
            in_code = not in_code
            continue
        if in_code:
            continue
        if line.startswith("#"):
            after_problem = line.strip() == "### Problem statement"
            bold_marks = 0
            continue
        if not line.strip():
            continue
        if after_problem and re.fullmatch(r"> \*\*[^*]+\*\*\s*", line):
            line = line.replace("**", "")
        after_problem = False
        plain = strip_quoted(line)
        if "**" in plain:
            bold_marks += plain.count("**")  # two marks to a phrase, which can wrap to the next line
            fault = ("a line starts with bold" if BOLD_START.match(plain) else
                     "a whole sentence is bold" if BOLD_SENTENCE.search(plain) else
                     "a section holds more than one bold phrase" if bold_marks > 2 else None)
            if fault:
                report(f"  bold L{n}: {fault} (standard 5.5): {line[:110]}")
        hit = BANNED.search(plain)
        if hit:
            report(f"  word L{n}: {hit.group(0)!r}: {line[:110]}")

    check_repeated_faults(path, lines, text, page=page is not None)
    check_research(lines, length_checked=typed is not None, proof=is_proof(path))
    check_counts(lines)
    check_commands(source)
    this_file = source, check_figures(path, lines, typed, page=page is not None), page is not None
    if letters:
        check_letters([this_file])
    check_task_ids(path, lines)

    contents = contents_lines(lines)
    run, start = 0, 0
    for n, line in enumerate(lines + [""], 1):
        is_item = re.match(r"^(- |\d+\. )", line) is not None and n not in contents
        if is_item:
            if run == 0:
                start = n
            run += 1
        elif line.strip() == "" and run and n < len(lines) and re.match(r"^(- |\d+\. )", lines[n] if n < len(lines) else ""):
            continue
        else:
            if run > 7:
                report(f"  list L{start}: {run} items")
            run = 0

    print("  first lines:")
    parts = re.split(r"^(#{2,3} .+)$", text, flags=re.M)
    for i in range(1, len(parts), 2):
        body = [l for l in parts[i + 1].splitlines() if l.strip() and l.strip() != "---"]
        first = body[0] if body else "(empty)"
        print(f"    {parts[i][:44]:46}| {first[:80]}")
    return this_file


WRITE_SKILL = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "write-doc", "SKILL.md")
MAX_OUTPUT = 24_000    # characters in all. A harness hides most of a longer output.


class Counted:
    """Standard output, with a count of the characters written to it."""

    def __init__(self, stream):
        self.stream, self.count = stream, 0

    def write(self, text):
        self.count += len(text)
        return self.stream.write(text)

    def flush(self):
        self.stream.flush()


def review_questions(skill_path=WRITE_SKILL):
    """The passes of the review, one line each, from their table in the write-doc skill."""
    try:
        with open(skill_path, encoding="utf-8") as f:
            text = f.read()
    except OSError:
        return []
    table = re.search(r"^ *\| Pass \| Look at \| It fails when \|\n *\|[-| ]+\|\n((?: *\|.*\|\n)+)", text, re.M)
    out = []
    for row in (table.group(1) if table else "").splitlines():
        cells = [re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", c.strip()) for c in re.split(r"(?<!\\)\|", row.strip()[1:-1])]
        if len(cells) == 3:
            out.append(f"{cells[0]}: {cells[1]}. It fails when: {cells[2][:1].lower() + cells[2][1:]}.")
    return out


NUM = r"(?:\d{1,3}|one|two|three|four|five|six|seven|eight|nine|ten|twenty|a hundred)"
MORE = r"(?:more|less|fewer|faster|slower|better|worse|bigger|larger|smaller|higher|lower|longer|shorter|cheaper|\w+er than)"
RATE = re.compile(rf"\b{NUM}(?: times)? out of(?: every)? {NUM}\b"
                  rf"|\b(?:one|1|{NUM} times) in(?: every)? {NUM}\b(?! (?:second|minute|hour|day|week|month|year|box|place))"
                  rf"|\b\d+(?:\.\d+)?(?: ?%| percent\b)|\b(?:twice|half|{NUM} times) as (?!long as)\w+"
                  rf"|\b{NUM} times {MORE}\b", re.I)
CAUSE = re.compile(r"\b(?:because|caused by|(?-i:thanks to)|due to)\b[^.!?|]{0,90}", re.I)
SENTENCE_END = re.compile(r"(?<!\bDr)(?<!\bMr)(?<!\bMrs)(?<!\bMs)[.!?]\s|\n\s*\n|\n(?=\s*(?:[-*+|#>]|\d+\. ))")
SOURCED = re.compile(r"\]\(|\]\[|https?://|\[\^|\(owner, ")
MOST_CLAIMS = 12


def type_named(name):
    """The one type that --type names: in full, by its short form in brackets, or by its last word."""
    names = [full for full, _ in type_limits().values()]
    short = re.search(r"\((\w+)\)$", name)
    wanted = {name.lower(), short.group(1).lower() if short else name.lower()}
    fits = [n for n in names if n.lower() in wanted] or [n for n in names if n.lower().split()[-1] in wanted]
    return fits[0] if len(fits) == 1 else None


def prose(path):
    """The text that a reader sees: comments, front matter and code blocks are blank. Line numbers stay."""
    with open(path, encoding="utf-8") as f:
        return "\n".join(page_lines(f.read()))


ONE_ANSWER = "For one yes or no, draw the reader's steps with their dates. "


def missing_figure(texts, kind):
    """True when no part of the document holds the figure that its type requires (figures.md 7.4)."""
    if kind.lower() in ("reference guide", "handoff", "merge doc", "prd"):
        return False
    if any(IMAGE.search(CODE_SPAN.sub("", t)) for t in texts):
        return False
    lines = "\n".join(texts).splitlines()
    sections = [n for n, line in enumerate(lines, 1) if re.match(r"^## \d+", line)]
    return kind.lower() != "plan" or not opens_with_steps(lines, sections)


def unsourced(text, pattern):
    """(line number, words) for each hit whose own sentence holds no source."""
    text = CODE_SPAN.sub(lambda m: " " * len(m.group(0)), text)
    ends = [0] + [m.end() for m in SENTENCE_END.finditer(text)] + [len(text)]
    for start, end in zip(ends, ends[1:]):
        if not SOURCED.search(text, start, end):
            for m in pattern.finditer(text, start, end):
                yield text.count("\n", 0, m.start()) + 1, " ".join(m.group(0).split())


def sourced_row(line):
    """A row of the findings table: its last cell holds the source of the whole row."""
    return line.startswith("|") and SOURCED.search(line.strip().strip("|").split("|")[-1]) is not None


def faults_for_review(files, kind, whole):
    """Each rate and reason with no source, then a missing figure, last. whole: the files are one document, with one figure."""
    texts = [prose(p) for p in files]
    out = []
    for name, pattern, fix in (
            ("claim", RATE, " links no source. Link what measured it, or say it with no number. "
                            "A price, a plan or a rule that the owner set can stay"),
            ("cause", CAUSE, ": who looked into it? When only the notes say so, cut the reason and keep the fix, or "
                             "name whose guess it is. A reason that somebody checked can stay, with who did, and so can "
                             "what any reader knows, and the owner's own reason for their rule. Another word for \"because\" is no fix")):
        found = [(f"{p} L{n}" if len(files) > 1 else f"L{n}", words) for p, t in zip(files, texts) for n, words in unsourced(t, pattern)
                 if not ((kind or "").lower() == "research document" and sourced_row(t.splitlines()[n - 1]))]
        for where, words in found[:MOST_CLAIMS]:
            out.append(f"  {name} {where}: {words!r}{fix}")
        if len(found) > MOST_CLAIMS:
            out.append(f"  {name}: {len(found) - MOST_CLAIMS} more like these")
    for path, name, part in ([(files[0], "", texts)] if whole or len(files) == 1 else [(p, f" {p}", [t]) for p, t in zip(files, texts)]):
        turn_off(path, say=False)    # each file has the settings of its own folder
        if "project" not in OFF and (kind or "").lower() not in ("", "merge doc") and project_fault(part[0].splitlines()):
            out.append(f"  project{name}: NOT FINISHED. The header line does not start with \"Project: <name> | \"")
        if is_proof(path):
            continue
        if "figure" not in OFF and path in NO_LEAD and any(IMAGE.search(CODE_SPAN.sub("", t)) for t in part):
            out.append(f"  figure{name}: NOT FINISHED. No lead figure is above the first section. Move the lead figure up when it "
                       "is below. Otherwise draw it, and leave the other pictures where they are")
        elif "figure" not in OFF and (path in NO_LEAD or kind and missing_figure(part, kind)):
            out.append(f"  figure{name}: NOT FINISHED. A {kind or 'page of this type'} requires one, and this page has none. A table, a short page, an "
                       f"email or a printout is no reason. Draw it now. {ONE_ANSWER if (kind or '').lower() == 'decision doc' else ''}Never offer to leave it out: only an owner who "
                       "already said so, or their own template, can drop it. In an edit, tell them")
    return out


def find_term(term, text):
    """The first use, as a word of its own if it can. It can wrap, or hold bold or a curly apostrophe."""
    words = [re.escape(w).replace("'", "['\u2019]") for w in term.replace("\u2019", "'").split()]
    loose = r"(?=[\s*_])[*_ \t]*\n?[>*_ \t]*".join(words)
    return re.search(rf"(?<![^\W_]){loose}(?:s|es|['\u2019]s)?(?![^\W_])", text, re.I) or re.search(loose, text, re.I)


def first_uses(files, terms):
    """One line for each term: where the page first uses it, cut to the words around it."""
    texts = [(p, IMAGE.sub(lambda m: " " * len(m.group(0)), prose(p))) for p in files]
    out = []
    for term in terms:
        hit = next(((p, t, m) for p, t in texts if (m := find_term(term, t))), None)
        if not hit:
            out.append(f"   - {term} | not in the page")
            continue
        p, text, m = hit
        start = text.rfind("\n", 0, m.start()) + 1
        line, at = text[start:].split("\n", 1)[0], m.start() - start
        cut = max(0, at - 100)
        n = text.count("\n", 0, start) + 1
        out.append((f"{p} {n}" if len(files) > 1 else f"{n:4}") + f" {term} | {line[cut:cut + 200].strip()}")
    return out


def show_for_review(files, out, taken):
    """Print each finished file, then the questions. taken: the characters that come after them."""
    questions = review_questions()
    room = MAX_OUTPUT - sum(map(len, questions)) - 1_000 - taken
    print("\n== review: the finished page, as its reader gets it. Read every line as that reader.")
    for p in files:
        with open(p, encoding="utf-8") as f:
            page = "\n".join(f"{n:4} {line}" for n, line in enumerate(f.read().splitlines(), 1))
        print(f"-- {p}")
        print(page if out.count + len(page) <= room else "  Too long to show here. Read the whole file now, in parts.")
    print("== review questions. Answer each one for every line of the page:")
    for q in questions or ["Not found. Read step 7 of the write-doc skill, and make each of its passes."]:
        print(f"  {q}")


def stop(message):
    print(message, file=sys.stderr)
    sys.exit(2)


def take_value(args, flag, wants):
    """Take a flag and its value out of the arguments, or stop when the value is not there."""
    at = args.index(flag)
    if len(args) <= at + 1 or args[at + 1].startswith("--"):
        stop(f"{flag} takes {wants}")
    value = args[at + 1]
    del args[at:at + 2]
    return value


args = sys.argv[1:]
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(errors="replace")    # a page can hold a letter that the terminal cannot show
sys.stdout = Counted(sys.stdout)
publish = "--publish" in args
review = "--review" in args
no_references = "--no-references" in args
args = [a for a in args if a not in ("--publish", "--no-references", "--review")]
page = kind = asked = None
terms = []
if "--terms" in args:
    terms = [t.strip() for t in take_value(args, "--terms", 'the terms, as "<one>; <two>"').split(";") if t.strip()]
if "--type" in args:
    types = "one of: " + ", ".join(name for name, _ in type_limits().values())
    asked = take_value(args, "--type", types)
    kind = type_named(asked)
    if not (kind or review):
        stop(f"--type takes {types}")
    DECLARED = type_limits()["research document"] if kind == "Research document" else None
    review = True    # only the writer of a page names its type, and that page needs its review
if "--page" in args:
    at = args.index("--page")
    page = type_limits().get(args[at + 1].lower()) if len(args) > at + 1 else None
    if not page:
        print("--page takes a document type, one of: " + ", ".join(name for name, _ in type_limits().values()),
              file=sys.stderr)
        sys.exit(2)
    del args[at:at + 2]
    if "--document" in args:
        print("--page tests one page at a time, so it does not go with --document", file=sys.stderr)
        sys.exit(2)
if args[:1] == ["--document"]:
    files = args[1:]
    POOLED_TEXT = "\n".join(open(p).read() for p in files)
    parts = []
    for p in files:
        parts.append(check(p, references=False, length=False, letters=False))
        if publish:
            check_publish(p, open(p).read().splitlines())
    print(f"== document of {len(files)} files")
    if files:
        turn_off(files[0], say=False)
    check_letters(parts)    # a letter keeps one meaning across the document's figures
    # The parts are one document, so the length counts them together, up to the first Appendix or References.
    words = 0
    for p in files:
        part = open(p).read().splitlines()
        words += words_before_appendix(part)
        if any(APPENDIX_OR_REFS.match(l) for l in part):
            break
    check_length(words, title_type(open(files[0]).read().splitlines()) if files else None)
    if not no_references:
        check_references([(p, open(p).read().splitlines()) for p in files], "the document")
else:
    for p in args:
        check(p, page=page)
        if publish:
            text = open(p).read()
            check_publish(p, page_lines(text) if page else text.splitlines(), page=page is not None)
whole = args[:1] == ["--document"]
shown = args[1:] if whole else args
if review and not shown:
    stop("--review takes a file, after the flags and their values")
if shown and review:
    if asked and not kind:
        report(f"  type: {asked!r} is not one of the standard's types, so no figure is asked for here. Follow the owner's "
               f"template. Or name one of: {types[8:]}", always=True)
    elif not (page or kind):
        report("  type: name the document's type with --type, so that its figure is checked too", always=True)
    uses = first_uses(shown, terms)
    faults = faults_for_review(shown, None if page else kind, whole)
    show_for_review(shown, sys.stdout, sum(map(len, uses + faults)))
    if terms:
        print("== first uses:")
        print("\n".join(uses))
        print("  next: go through each first use above. When neither it nor the next line says what the term is, the reader "
              "is stuck. Explain it. When the input does not, ask the owner now, even after a question that you called the last")
    else:
        print("  next: list each name, nickname, place, unit and term that this reader has not met. "
              "Run this again with --terms \"<one>; <two>\"")
    print("  next: fix each finding and each failed question, then run this again. "
          "Ask what only the owner knows now, before the hand-over. "
          "With nobody to ask, mark each gap as open in the page, and name it in the first sentence of your reply. "
          "End with one question that covers them all.")
    for fault in faults:
        report(fault, always=True)
    if any("NOT FINISHED" in f for f in faults):
        sys.exit(3)
elif shown:
    print("  next: a clean scan is not the review. If you wrote this file, run this again with --review, "
          "for the write-doc skill's review step.")
