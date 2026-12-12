"""Emit the plain-source front, solver, and deferred payloads."""
import argparse
from pathlib import Path
import shutil
import subprocess
import sys

from shorten import shorten
from tiered import build


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', nargs='?', type=Path,
                        default=Path(__file__).with_name('readable.py'))
    parser.add_argument('--locals-only', action='store_true',
                        help='Emit the untiered solver with its readable global names')
    parser.add_argument('--output-dir', type=Path,
                        help='Write generated source files to this directory')
    args = parser.parse_args()
    source = shorten(args.source.read_text(), rename_globals=not args.locals_only)
    if args.locals_only:
        if args.output_dir:
            parser.error('--locals-only emits to standard output')
        sys.stdout.write(source)
        return
    front, solver, sinks, many, many_buckets = build(source)
    tools = Path(__file__).resolve().parent
    default_source = args.source.resolve() == tools / 'readable.py'
    if args.output_dir is None:
        if default_source:
            front = (tools.parent / 'main.py').read_text()
        sys.stdout.write(front)
        return
    args.output_dir.mkdir(parents=True, exist_ok=True)
    (args.output_dir / 'main.py').write_text(front)
    (args.output_dir / 'solver.py').write_text(solver)
    (args.output_dir / 'sinks.py').write_text(sinks)
    (args.output_dir / 'many.py').write_text(many)
    (args.output_dir / 'many_buckets.py').write_text(many_buckets)
    if default_source:
        subprocess.run(['patch', '--batch', '--silent', '-p1', '-i', str(tools / 'task126.diff')],
                       cwd=args.output_dir, check=True)
        subprocess.run(['patch', '--batch', '--silent', '-p1', '-i', str(tools / 'task128.diff')],
                       cwd=args.output_dir, check=True)
        subprocess.run(['patch', '--batch', '--silent', '-p1', '-i', str(tools / 'task129.diff')],
                       cwd=args.output_dir, check=True)
        subprocess.run(['patch', '--batch', '--silent', '-p1', '-i', str(tools / 'task132.diff')],
                       cwd=args.output_dir, check=True)
        subprocess.run(['patch', '--batch', '--silent', '-p1', '-i', str(tools / 'task138.diff')],
                       cwd=args.output_dir, check=True)
        for name in ('compact.py', 'edgeless.py', 'components.py', 'uniform.py', 'chain.py', 'fan.py', 'zero_cycle.py'):
            target = args.output_dir / name
            source = tools.parent / name
            if target.resolve() != source:
                shutil.copyfile(source, target)



if __name__ == '__main__':
    main()
