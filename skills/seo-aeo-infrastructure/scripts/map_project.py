#!/usr/bin/env python3
"""Local index of project entry points. No network, code execution or writes."""
import argparse
import json
import os
import re
import stat
from pathlib import Path

SKIP = set("node_modules vendor dist build coverage target out tmp cache backups logs uploads fixtures snapshots __pycache__ venv".split())
RULES = {
    "project": r"^(readme|agents|claude|roadmap|project|requirements|state|control-board|.*(?:seo|aeo|acquisition).*context)\.md$",
    "stack": r"^(package\.json|composer\.json|go\.mod|gemfile|cargo\.toml|pyproject\.toml|requirements\.txt|wp-config-sample\.php|manage\.py|.*\.csproj|.*\.gradle|pom\.xml|pubspec\.yaml|(?:next|nuxt|astro|vite|gatsby|svelte|hugo|docusaurus)\.config\..+)$",
    "delivery": r"^(middleware|proxy|wrangler|vercel|netlify|nginx|cloudflare|redirects|_redirects|_headers|dockerfile|caddyfile|serverless|cron)([.-].*)?$",
    "visibility": r"robots|sitemap|canonical|hreflang|opengraph|metadata|json[-_.]?ld|structured[-_.]?data|llms\.txt|(^|[._-])(seo|aeo)([._-]|$)",
    "rendering": r"^(page|layout|routes?|urls|index|app|router|i18n|locale|template|single|archive|base|head|theme)\.",
    "measurement": r"analytics|posthog|consent|telemetry|tracking|attribution|search.console|openseo|openaeo|tag.manager|sentry|instrumentation",
    "outcomes": r"quote|pricing|checkout|lead|signup|register|contact|conversion|donat|subscri|booking|order|activation|payment|webhook|onboard",
    "content": r"cms|sanity|contentful|wordpress|strapi|product|categor|article|(?<!p)review|catalog|destination|author|location|inventory",
}
DEPS = set("next nuxt astro gatsby react vue svelte express @sveltejs/kit @astrojs/sitemap next-seo next-intl @nuxtjs/sitemap posthog-js posthog-node @sentry/nextjs @vercel/analytics @supabase/supabase-js stripe sanity contentful @shopify/hydrogen @docusaurus/core".split())
SENSITIVE = re.compile(r"(^|[./_-])(env|secrets?|private-key|credentials?|tokens?|passwords?|sessions?|customers?|id_rsa|authdata|exports?|dumps?|pii)([./_-]|$)|@|[0-9]{8,}|[a-z0-9_-]{48,}", re.I)
def path_suffix_ignored(name):
    return Path(name).suffix.lower() in {'.png','.svg','.jpg','.jpeg','.gif','.webp','.avif','.ico','.pdf','.zip','.map','.csv','.sql','.log','.woff','.woff2','.mp4','.jsonl'}

def inspect(root, limit):
    hits = {key: [] for key in RULES}
    packages = {}
    errors = []
    count = 0
    def failed(_):
        errors.append(1)
    for parent, dirs, files in os.walk(root, onerror=failed, followlinks=False):
        base = Path(parent)
        dirs[:] = sorted(x for x in dirs if (not x.startswith('.') or x=='.planning')
                         and x.lower() not in SKIP and not SENSITIVE.search(x)
                         and not (base/x).is_symlink())
        for name in sorted(files):
            if name.startswith('.') or SENSITIVE.search(name) or path_suffix_ignored(name):
                continue
            path = base/name
            try:
                info = path.lstat()
                if not stat.S_ISREG(info.st_mode):
                    continue
                count += 1
                rel = path.relative_to(root).as_posix()
                for key, pattern in RULES.items():
                    if re.search(pattern, name, re.I):
                        hits[key].append(rel)
                if name == 'package.json' and info.st_size <= 512000:
                    data = json.loads(path.read_bytes())
                    if not isinstance(data, dict):
                        raise ValueError()
                    keys = {k for section in ('dependencies','devDependencies','peerDependencies')
                            if isinstance(data.get(section), dict) for k in data[section]}
                    packages[rel] = sorted(keys & DEPS)
            except (OSError, ValueError, RecursionError):
                failed(None)
    def priority(s):
        historical = re.search(r'\.dc\.html$|(^|/)(tests?|spec|e2e|test-fixtures|isolation-probe|emails|docs|scripts|archives?)(/|$)|\.(test|spec)\.',s)
        if s.startswith('.planning/') and s.count('/')>1:
            historical=True
        main = re.search(r'(^|/)(src|web|app|pages|templates|public|routes|lib|views)/',s)
        if '/' not in s or s.startswith('.planning/') and s.count('/')==1:
            main=True
        return (bool(historical), not bool(main), s.count('/'), s)
    return {'files_considered':count, 'read_errors':len(errors), 'known_package_signals':packages,
            'entry_points':{k:{'count':len(v),'sample':sorted(v,key=priority)[:limit]} for k,v in hits.items()}}
if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('root',type=Path)
    parser.add_argument('--limit',type=int,default=10,help='sample size per category')
    args=parser.parse_args()
    if not args.root.is_dir() or args.limit<1 or args.root.resolve().parent==args.root.resolve():
        parser.error('Choose a specific project directory and a positive sample size')
    print(json.dumps(inspect(args.root.resolve(),args.limit),indent=2))
