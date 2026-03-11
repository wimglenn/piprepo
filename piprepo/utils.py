import re
from piprepo.exceptions import InvalidFileName


# https://github.com/pypa/setuptools/blob/aa41a7a58d0e1cd0dd6715b2d4057666410114c7/pkg_resources/__init__.py#L2266-L2277
_EGG_NAME = re.compile(
    r"""
    (?P<name>[^-]+) (
        -(?P<ver>[^-]+) (
            -py(?P<pyver>[^-]+) (
                -(?P<plat>.+)
            )?
        )?
    )?
    """,
    re.VERBOSE | re.IGNORECASE,
).match


def normalize(project):
    ''' get PEP-503 normalized project name '''
    return re.sub(r"[-_.]+", "-", project).lower()


def get_project_name_from_file(filename):
    # PEP-440 compliant version
    # https://www.python.org/dev/peps/pep-0440/#appendix-b-parsing-version-strings-with-regular-expressions
    pep440 = r'([1-9]\d*!)?(0|[1-9]\d*)(\.(0|[1-9]\d*))*((a|b|rc)(0|[1-9]\d*))?(\.post(0|[1-9]\d*))?(\.dev(0|[1-9]\d*))?'

    # find project name for .eggs
    if filename.endswith('.egg'):
        return normalize(_EGG_NAME(filename).group('name'))
    match = re.search(r'(.*)-{}.*'.format(pep440), filename)
    if match:
        return normalize(match.group(1))
    # raise an exception if filename is not a valid python package
    raise InvalidFileName(filename)
