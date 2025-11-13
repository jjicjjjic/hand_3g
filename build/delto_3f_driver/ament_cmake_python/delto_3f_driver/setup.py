from setuptools import find_packages
from setuptools import setup

setup(
    name='delto_3f_driver',
    version='0.0.1',
    packages=find_packages(
        include=('delto_3f_driver', 'delto_3f_driver.*')),
)
