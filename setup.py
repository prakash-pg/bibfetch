from setuptools import setup, find_packages

setup(
    name="bibfetch",
    version="0.1.0",
    packages=find_packages(),
    install_requires=["requests>=2.31.0"],
    entry_points={
        "console_scripts": [
            "bibfetch=bibfetch.cli:main",
        ],
    },
    python_requires=">=3.10",
)
