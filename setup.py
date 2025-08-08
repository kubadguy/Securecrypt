from setuptools import setup, find_packages
import pathlib

# Get README content for PyPI
here = pathlib.Path(__file__).parent.resolve()
long_description = (here / "README.md").read_text(encoding="utf-8")

setup(
    name="securecrypt",
    version="0.1.0",
    author="Your Name",
    author_email="you@example.com",
    description="Pluggable encryption and routing system with multiple DB backends.",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/securecrypt",
    packages=find_packages(),
    include_package_data=True,
    install_requires=[
        "bcrypt",
        "mysql-connector-python",
        "psycopg2-binary"
    ],
    python_requires=">=3.7",
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Topic :: Security :: Cryptography",
        "Intended Audience :: Developers"
    ],
    license="MIT",
)
