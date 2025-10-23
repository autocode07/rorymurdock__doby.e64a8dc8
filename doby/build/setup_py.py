"""Doby class build testing"""
import logging
from doby import utils
from doby.build import imports


def build_setup(config):
    """Build the setup.py file"""
    """TODO: Implement this function"""
    
    # Extract configuration values with defaults
    package_name = config.get('name', 'unknown_package')
    version = config.get('version', '0.1.0')
    description = config.get('description', '')
    author = config.get('author', '')
    author_email = config.get('author_email', '')
    url = config.get('url', '')
    packages = config.get('packages', [package_name])
    install_requires = config.get('install_requires', [])
    
    # Build the setup.py content
    setup_content = f'''from setuptools import setup, find_packages

setup(
    name="{package_name}",
    version="{version}",
    description="{description}",
    author="{author}",
    author_email="{author_email}",
    url="{url}",
    packages={packages if isinstance(packages, list) else ["find_packages()"]},
    install_requires={install_requires},
    python_requires=">=3.6",
)
'''
    
    # Write the setup.py file
    setup_file_path = config.get('output_dir', '.') + '/setup.py'
    
    try:
        with open(setup_file_path, 'w') as f:
            f.write(setup_content)
        logging.info(f"Successfully created setup.py at {setup_file_path}")
    except Exception as e:
        logging.error(f"Failed to create setup.py: {e}")
        raise
