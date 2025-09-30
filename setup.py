from setuptools import setup, find_packages

setup(
    name="asset_bundle_project",
    version="0.1.0",
    packages=find_packages(),
    install_requires=[
        # add your dependencies here
        "databricks-cli",
        "databricks-bundle",
    ],
    python_requires=">=3.10,<3.12",
)
