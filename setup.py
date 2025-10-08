
from setuptools import setup, find_packages

setup(
    name='sea-sec-cli',
    version='0.1.0',
    packages=find_packages(),
    install_requires=[
        'weasyprint',
        'jinja2',
    ],
    entry_points={
        'console_scripts': [
            'sea-sec=sea_sec.reporter:main',
        ],
    },
)
