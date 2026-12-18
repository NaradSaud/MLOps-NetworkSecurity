from setuptools import find_packages, setup
from typing import List


def get_requirements() -> List[str]:
    """
    this function will return list of requirements
    """
    requirement_lst:List[str] = []
    try:
        with open('requirements.txt', "r") as file:
            # read lines from the files
            lines = file.readlines()
            # process each line
            for line in lines:
                requirement = line.strip()
                # ignore empty lines and -e .
                if requirement and requirement != "-e .":
                    requirement_lst.append(requirement)
    except FileNotFoundError:
        print('requirement.txt file not found')
    return requirement_lst
# print(get_requirements())

setup (
    name = "narad",
    version="0.0.1",
    author= "narad",
    author_email="naradsaud29@gmail.com",
    packages= find_packages(),
    install_requires = get_requirements()
)