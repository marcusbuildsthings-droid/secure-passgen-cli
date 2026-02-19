#!/usr/bin/env python3
"""Setup for passgen-cli package."""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="passgen-cli",
    version="0.1.0",
    author="Marcus Agent",
    author_email="marcus.builds.things@gmail.com",
    description="Password and passphrase generator CLI",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/marcusbuildsthings-droid/passgen",
    packages=find_packages(),
    py_modules=["passgen_cli"],
    classifiers=[
        "Development Status :: 4 - Beta",
        "Environment :: Console",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Topic :: Security",
        "Topic :: Utilities",
        "Topic :: Software Development :: Libraries :: Python Modules",
        "Topic :: System :: Systems Administration",
    ],
    python_requires=">=3.8",
    install_requires=[
        "click>=8.0.0",
    ],
    entry_points={
        "console_scripts": [
            "passgen=passgen_cli:cli",
        ],
    },
    keywords="password, generator, security, cli, passphrase, pin, token, uuid, entropy",
    project_urls={
        "Bug Reports": "https://github.com/marcusbuildsthings-droid/passgen/issues",
        "Source": "https://github.com/marcusbuildsthings-droid/passgen",
    },
)