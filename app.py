"""Entry point for the Maximo integration runtime application."""
import argparse
import sys
from pathlib import Path

from maximo_integration import MaximoConfig, MaximoClient


def find_point(cfg, name, direction):
    points = cfg.get_source_points() if direction == 'source' else cfg.get_destination_points()
    for p in points:
        if p.name == name:
            return p
    return None


def main():
    parser = argparse.ArgumentParser(description="Maximo integration runtime")
    parser.add_argument('--config', '-c', default='MAXIMOPRJ.xml',
                        help='path to project configuration file')
    parser.add_argument('--direction', '-d', choices=['source', 'dest'], default='source',
                        help='whether the point is a source or a destination')
    parser.add_argument('--point', '-p', required=True,
                        help='name of the source/destination point to invoke')
    parser.add_argument('--payload', '-f', required=True,
                        help='file containing XML payload to send')
    args = parser.parse_args()

    config_path = Path(args.config)
    if not config_path.exists():
        print(f"Configuration file not found: {config_path}", file=sys.stderr)
        sys.exit(1)

    cfg = MaximoConfig(config_path)
    pt = find_point(cfg, args.point, args.direction)
    if pt is None:
        print(f"Point '{args.point}' not found in direction '{args.direction}'", file=sys.stderr)
        sys.exit(1)

    xml = Path(args.payload).read_text(encoding='utf-8')
    client = MaximoClient(cfg)
    if args.direction == 'source':
        result = client.call_source(pt, xml)
    else:
        result = client.call_destination(pt, xml)

    sys.stdout.write(result)


if __name__ == '__main__':
    main()
