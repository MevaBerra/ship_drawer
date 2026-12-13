from glob import glob
from setuptools import setup

package_name = 'ship_drawer'

setup(
    name=package_name,
    version='0.0.0',
    packages=[package_name],
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/launch', glob('launch/*.py')),
        ('share/' + package_name + '/worlds', glob('worlds/*.world')),
        ('share/' + package_name + '/models/simple_ship',
            glob('models/simple_ship/*')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='meva',
    maintainer_email='meva@todo.todo',
    description='Gemi ile ay-yildiz rotasi cizimi',
    license='Apache-2.0',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'crescent_node = ship_drawer.crescent_node:main',
            'star_node = ship_drawer.star_node:main',
        ],
    },
)
