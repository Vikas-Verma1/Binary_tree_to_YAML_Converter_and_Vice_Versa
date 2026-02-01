from setuptools import setup, find_packages

setup(
    name="binary_tree_pkg",
    version="0.1.0",
    packages=find_packages(),
    install_requires=[
        "PyYAML",
    ],
    author="Your Name",
    description="A binary tree implementation with YAML integration for CFD-FOSSEE screening.",
)