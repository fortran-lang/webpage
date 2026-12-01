"""Module containing functions specific to the fortran-lang website."""

import yaml
from pathlib import Path
from collections import Counter
import json


def update_json_files() -> None:
    """Update the JSON files that define the webpage configuration."""
    root = Path(__file__).parent

    # --- Update references

    with open(root / "data" / "learning.yml", "r") as f:
        conf = yaml.safe_load(f)
    conf["reference_books"] = conf["reference-books"]
    conf["reference_courses"] = conf["reference-courses"]
    conf["reference_links"] = conf["reference-links"]
    conf["reference_course_providers"] = conf["reference-course-providers"]
    conf["reference_ebooks"] = conf["reference-ebooks"]
    with open(root / "data" / "fortran_learn.json", "w") as f:
        json.dump(conf, f)

    # --- Update package index tags

    with open(root / "data" / "package_index.yml", "r") as f:
        fortran_index = yaml.safe_load(f)
    fortran_index_tags = []
    categories = [
        "libraries",
        "data-types",
        "strings",
        "programming",
        "graphics",
        "interfaces",
        "examples",
        "scientific",
        "io",
        "numerical",
    ]
    fortran_packages = {}

    for package in fortran_index:
        if package is None:
            continue
        fortran_index_tags += package.get("tags", "").split()

        for category in categories:
            if category in package["categories"].split():
                if fortran_packages.get(category, None):
                    fortran_packages[category].append(package)
                else:
                    fortran_packages[category] = [package]

    fortran_index_tags_data = Counter(fortran_index_tags)

    # An alphabetically ordered list of the 50 most used tags
    top_features_tags = sorted(
        [
            item[0]
            for item in sorted(
                fortran_index_tags_data.items(), key=lambda x: x[1], reverse=True
            )
            if item[0] != "None" and item[1] > 0
        ][:50]
    )
    fortran_tags = {"tags": top_features_tags}

    with open(root / "data" / "fortran_tags.json", "w") as f:
        json.dump(fortran_tags, f)
    with open(root / "data" / "fortran_package.json", "w") as f:
        json.dump(fortran_packages, f)
