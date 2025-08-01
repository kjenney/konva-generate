#!/usr/bin/env python3
import argparse
import yaml
import json
from jinja2 import Environment, FileSystemLoader

def load_config(path):
    with open(path) as f:
        return yaml.safe_load(f)

def main():
    p = argparse.ArgumentParser(
        description="Generate a KonvaJS HTML animation from YAML config"
    )
    p.add_argument("-c", "--config", default="config.yaml",
                   help="YAML configuration file")
    p.add_argument("-t", "--template", default="animation_template.html.j2",
                   help="Jinja2 HTML template")
    p.add_argument("-o", "--output", default="animation.html",
                   help="Output HTML file")
    args = p.parse_args()

    cfg = load_config(args.config)
    env = Environment(
        loader=FileSystemLoader("."),
        trim_blocks=True,
        lstrip_blocks=True
    )
    # enable tojson filter
    env.filters["tojson"] = lambda v: json.dumps(v)

    template = env.get_template(args.template)
    # Sanity: ensure scenes list exists
    scenes = cfg.get("scenes", [])
    # No custom JS movement: the template will only use static shapes and Konva.Sprite from sprite sheets.
    rendered = template.render(
        title=cfg.get("title", "KonvaJS Animation"),
        loop_interval=cfg.get("loop_interval", 4000),
        scenes=scenes
    )

    with open(args.output, "w") as out:
        out.write(rendered)
    print(f"✔️  Generated {args.output}")

if __name__ == "__main__":
    main()
