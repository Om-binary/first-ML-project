from setuptools import find_packages ,setup
from typing import List
def get_requirements()->list[str]:
    requirements_list= list[str]=[]
    return requirements_list

setup(
name= 'Project 1',
version='0.0.1',
author='Om',
auther_email='dhaneom.edu@gmail.com',
packages= find_packages(),
install_requires = get_requirements(),
)