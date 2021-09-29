#!/usr/bin/env python

import os
import sys
from setuptools import setup, find_packages

# This is the release, version internal builds have a append build id.
VERSION_BASE  = (2,0,0)

classifiers = [
    "Development Status :: 4 - Beta",
    "Intended Audience :: Developers",
    "License :: OSI Approved :: GNU Affero General Public License v3",
    "Programming Language :: Python",
    "Operating System :: OS Independent",
    "Topic :: Software Development :: Libraries",
    "Topic :: Utilities",
    "Environment :: Web Environment",
    "Framework :: Django",
]


def root_dir():
    try:
        return os.path.dirname(__file__)
    except NameError:
        return '.'


long_desc = open(os.path.join(root_dir(), 'README')).read()
install_requires = [
    "Django>=2.2",
    "deprecated"
]

def get_version():
    version = list(VERSION_BASE)
    version_build = None
    is_help = False
    parser_state = 'search'
    to_remove =[]

    for arg in sys.argv:

        if parser_state == 'version_expected':
            version_build = arg
            to_remove.append(arg)
            parser_state = 'version_found'
            break

        elif parser_state == 'search':
            if arg in ('--help', '--help-commands'):
                is_help = True
                break

            if arg.startswith('--set-buildid'):
                to_remove.append(arg)
                if '=' in arg:
                    _, version_build = arg.split('=')
                    parser_state = 'version_found'
                    break
                else:
                    parser_state = 'version_expected'

    if parser_state == 'version_expected':
        print("'--set-buildid' requires a build id")
        sys.exit(1)

    if parser_state == 'version_found':
        version.append(version_build)

    ## Remove our additions here,
    #  we can't remove them while iterating
    #  over the list we are modifying.
    for arg in to_remove:
        sys.argv.remove(arg)

    return version


__version__ = ".".join(map(str,get_version()))

setup_args = dict(
    name='django-dag',
    version=__version__,
    url='https://github.com/bva-icx/django-dag',
    author='Alessandro Pasotti',
    author_email='apasotti@gmail.com',
    license='GNU Affero General Public License v3',
    packages=find_packages(exclude=['docs','tests','tests.*']),
    include_package_data= True,
    package_dir={'django_dag': 'django_dag'},
    description='Directed Acyclic Graph implementation for Django 2+',
    classifiers=classifiers,
    long_description=long_desc,
    install_requires=install_requires
)


if __name__ == '__main__':
    setup(**setup_args)
